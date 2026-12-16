# 31 · Fixed-size block pool (embedded basics list; not reported)
# All memory is taken once at start: count blocks of block_size bytes. allocate()
# returns a free block's index in O(1), or -1 when the pool is used up; deallocate(idx)
# gives it back in O(1). No allocation after construction (no surprise latency).
#
# clarify:
# one thread; the caller frees each block once and only blocks of this pool
# core idea: a free list (a stack of free block numbers) linked through next_free.

NONE = -1


# T: O(1) allocate / deallocate, O(count) construction; S: O(block_size * count).
class BlockPool:
    def __init__(self, block_size, count):
        self.size = block_size
        # memory = all blocks back to back
        self.memory = bytearray(block_size * count)
        # next_free[idx] = the free block after idx (in C this lives inside block idx)
        self.next_free = [NONE] * count
        self.head = NONE
        for idx in range(count - 1, -1, -1):
            self.next_free[idx] = self.head
            self.head = idx

    def allocate(self):
        if self.head == NONE:
            return -1
        idx = self.head
        self.head = self.next_free[idx]
        return idx

    def deallocate(self, idx):
        self.next_free[idx] = self.head
        self.head = idx

    def block(self, idx):
        start = idx * self.size
        return memoryview(self.memory)[start:start + self.size]


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    pool = BlockPool(8, 2)
    first = pool.allocate()
    second = pool.allocate()
    check("two-blocks", first == 0 and second == 1)
    check("used-up", pool.allocate() == -1)
    pool.block(second)[0] = 42
    pool.deallocate(first)
    check("reuse-freed", pool.allocate() == 0 and pool.block(second)[0] == 42)


main()

# follow-up:
# 1. in C -> union { block data; Block *next; }; head pointer, no index math
# 2. several threads -> one mutex, or a lock-free stack (CAS on head; watch ABA)
# 3. several sizes -> one pool per size class (slab allocator)
