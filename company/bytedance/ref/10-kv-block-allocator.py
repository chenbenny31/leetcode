# 10 · Paged KV Cache (infra practice) — block allocation and copy on write
# Manage num_blocks blocks of block_size tokens. Return one success flag per
# operation and the final number of free blocks.
#
# clarify:
# ("add", seq, n) -> allocate enough blocks for n tokens, including a partial tail
# ("append", seq) -> grow by one token, copying a shared partial tail first
# ("fork", parent, child) -> share all blocks until a write
# ("free", seq) -> release blocks once their last reference disappears
# names -> valid for each operation
# insufficient capacity -> return False without changing any sequence


# Initialize the free list in O(num_blocks).
# T: O(1) per append, O(b) for b blocks touched, S: O(blocks + sequences + references)
# core idea: each sequence holds block ids. A zero reference count frees a block.
def run(ops, num_blocks, block_size):
    # Reuse released blocks before taking an unused block.
    free = list(range(num_blocks - 1, -1, -1))
    # refs[b] = how many sequences have block b in their table
    refs = [0] * num_blocks
    # table[seq] = block ids holding seq's tokens, in token order
    table = {}
    # length[seq] = tokens stored for seq
    length = {}
    out = []

    def allocate():
        block = free.pop()
        refs[block] = 1
        return block

    def release(block):
        refs[block] -= 1
        if refs[block] == 0:
            free.append(block)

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
                blocks.append(allocate())
            table[seq] = blocks
            length[seq] = tokens
            out.append(True)

        elif kind == "append":
            seq = op[1]
            blocks = table[seq]
            need_block = length[seq] % block_size == 0
            copy_tail = not need_block and refs[blocks[-1]] > 1

            # Check capacity before changing either sequence.
            if (need_block or copy_tail) and not free:
                out.append(False)
                continue

            if need_block:
                blocks.append(allocate())
            elif copy_tail:
                # Copy on write. Other sequences keep the original partial block.
                old_tail = blocks[-1]
                blocks[-1] = allocate()
                release(old_tail)
            length[seq] += 1
            out.append(True)

        elif kind == "fork":
            parent = op[1]
            child = op[2]
            # Copy the block ids. Both sequences still point to the same blocks.
            table[child] = list(table[parent])
            length[child] = length[parent]
            for block in table[child]:
                refs[block] += 1
            out.append(True)

        elif kind == "free":
            seq = op[1]
            for block in table[seq]:
                release(block)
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
