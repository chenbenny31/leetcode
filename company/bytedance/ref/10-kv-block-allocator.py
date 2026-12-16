# Paged KV-cache block allocator (inference-infra practice, reconstructed in the
# ByteDance "business logic over a data structure" style; not a reported problem).
# The GPU has num_blocks KV blocks of block_size tokens each. Process ops in order and
# return (results, free blocks at the end); every op appends True or False:
# - ("add", seq, n): new sequence with n prompt tokens -> ceil(n / block_size) blocks.
#   Not enough free blocks -> False and allocate nothing.
# - ("append", seq): one more token. A new block is needed when the last block is
#   full; when the last block is shared with another sequence and not full, copy it
#   first (copy-on-write). No free block when one is needed -> False, nothing changes.
# - ("fork", parent, child): child shares all of parent's blocks (beam / parallel
#   sampling). Always True.
# - ("free", seq): drop seq; a block goes back to the pool when nobody uses it.
# Assume seq names are valid for each op (add only new names, others only existing).
# core idea: free list + refcount per block + block table per sequence, like OS pages.


# Dispatch per op; every op is O(blocks of that sequence) at most.
# T: O(total ops + total blocks touched), S: O(num_blocks + sequences).
def run(ops, num_blocks, block_size):
    # free = unused block ids; pop() hands out the smallest id first
    free = list(range(num_blocks - 1, -1, -1))
    # refs[b] = how many sequences have block b in their table
    refs = [0] * num_blocks
    # table[seq] = block ids holding seq's tokens, in token order
    table = {}
    # length[seq] = tokens stored for seq
    length = {}
    out = []

    def take():
        blk = free.pop()
        refs[blk] = 1
        return blk

    def release(blk):
        refs[blk] -= 1
        if refs[blk] == 0:
            free.append(blk)

    for op in ops:
        kind = op[0]
        if kind == "add":
            seq = op[1]
            tokens = op[2]
            need = (tokens + block_size - 1) // block_size
            if need > len(free):
                out.append(False)
                continue
            blocks = []
            for _ in range(need):
                blocks.append(take())
            table[seq] = blocks
            length[seq] = tokens
            out.append(True)

        elif kind == "append":
            seq = op[1]
            blocks = table[seq]
            full = length[seq] % block_size == 0
            # writing into a shared block would change the other sequence too
            shared = len(blocks) > 0 and refs[blocks[-1]] > 1
            if full or shared:
                if len(free) == 0:
                    out.append(False)
                    continue
                if full:
                    blocks.append(take())
                else:
                    old = blocks[-1]
                    blocks[-1] = take()
                    release(old)
            length[seq] += 1
            out.append(True)

        elif kind == "fork":
            parent = op[1]
            child = op[2]
            table[child] = list(table[parent])
            length[child] = length[parent]
            for blk in table[child]:
                refs[blk] += 1
            out.append(True)

        elif kind == "free":
            seq = op[1]
            for blk in table[seq]:
                release(blk)
            del table[seq]
            del length[seq]
            out.append(True)

        else:
            out.append(False)

    return out, len(free)


def test(label, ops, num_blocks, block_size, want):
    print(label, "PASS" if run(ops, num_blocks, block_size) == want else "FAIL")


def main():
    ops = [
        ("add", "a", 3),
        ("fork", "a", "b"),
        ("append", "b"),
        ("append", "a"),
        ("append", "a"),
        ("add", "c", 1),
        ("free", "b"),
        ("add", "c", 1),
    ]
    want = ([True, True, True, True, True, False, True, True], 0)
    test("cow-full-oom-free", ops, 4, 2, want)
    test("add-too-big-takes-nothing", [("add", "a", 5)], 2, 2, ([False], 2))


main()

# follow-up:
# 1. out of blocks mid-decode -> preempt the newest sequence: free it, requeue, recompute
# 2. swap instead of recompute -> second pool for CPU blocks; move the table entries
# 3. share prompts across requests -> hash each full block with its prefix (file 13)
