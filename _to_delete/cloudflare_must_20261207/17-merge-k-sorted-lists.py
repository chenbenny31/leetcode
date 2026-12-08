# 17 · Merge k Sorted Lists (Cloudflare phone screen 2025-12, Hard) — LC 23
# merge k ascending linked lists into one ascending list, reusing the nodes; return head.
# In the report this one was explained only, no code: say solution 1 and its T / S
#
# clarify:
# empty lists / k = 0 -> skip / return None
# dups -> kept
# reuse nodes or allocate? -> reuse
# ranges -> k <= 1e4, N <= 1e4 nodes total

import heapq


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# ==================== solution 1: min-heap of heads (start here) ====================
# also works for streams / iterators

# core idea: min-heap of each list's cur head; pop the smallest, push its next
# T: O(N log k), S: O(k)
def merge_k_lists(lists):
    # heads[idx] = next unmerged node of list idx
    heads = list(lists)
    # (val, list idx) of each non-empty head; the idx breaks ties, nodes can't compare
    heap = []
    for idx in range(len(heads)):
        if heads[idx]:
            heapq.heappush(heap, (heads[idx].val, idx))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, idx = heapq.heappop(heap)
        tail.next = heads[idx]
        tail = heads[idx]
        heads[idx] = heads[idx].next
        # refill from the list just taken from
        if heads[idx]:
            heapq.heappush(heap, (heads[idx].val, idx))
    return dummy.next


# ==================== solution 2: divide and conquer ====================
# merge each half of the lists, then merge the two results; log k levels, no heap

# merges two sorted lists, returns head
def merge_two(left, right):
    dummy = ListNode(0)
    tail = dummy
    while left and right:
        if left.val <= right.val:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next
    if left:
        tail.next = left
    else:
        tail.next = right
    return dummy.next


# T: O(N log k), S: O(log k) — recursion
def merge_k_lists_divide(lists):
    # merges lists[lo..hi] (inclusive), returns head
    def merge_range(lo, hi):
        if lo > hi:
            return None
        if lo == hi:
            return lists[lo]
        mid = (lo + hi) // 2
        left = merge_range(lo, mid)
        right = merge_range(mid + 1, hi)
        return merge_two(left, right)

    return merge_range(0, len(lists) - 1)


# ==================== follow-up 2 ====================
# k sorted arrays / iterators -> same heap with (value, source idx, position)

# arrays: the heap holds (value, array idx, position in that array)
def merge_k_arrays(arrays):
    heap = []
    for i in range(len(arrays)):
        if arrays[i]:
            heapq.heappush(heap, (arrays[i][0], i, 0))
    out = []
    while heap:
        val, i, pos = heapq.heappop(heap)
        out.append(val)
        if pos + 1 < len(arrays[i]):
            heapq.heappush(heap, (arrays[i][pos + 1], i, pos + 1))
    return out


# iterators have no position: keep the iterator and pull its next value (no None values)
def merge_k_iters(iters):
    heap = []
    for i in range(len(iters)):
        first = next(iters[i], None)
        if first is not None:
            heapq.heappush(heap, (first, i))
    out = []
    while heap:
        val, i = heapq.heappop(heap)
        out.append(val)
        nxt = next(iters[i], None)
        if nxt is not None:
            heapq.heappush(heap, (nxt, i))
    return out


# ==================== follow-up 3 ====================
# inputs too big for memory -> heap over k file readers, write the output in chunks

# each input file holds sorted ints, one per line; memory holds one line per file plus
# the output buffer
def merge_files(paths, out_path, chunk=1000):
    files = []
    for path in paths:
        files.append(open(path))
    heap = []
    for i in range(len(files)):
        line = files[i].readline()
        if line:
            heapq.heappush(heap, (int(line), i))

    # buf = output lines not written yet; written chunk lines at a time
    buf = []
    with open(out_path, "w") as out:
        while heap:
            val, i = heapq.heappop(heap)
            buf.append(str(val) + "\n")
            if len(buf) == chunk:
                out.writelines(buf)
                buf = []
            # readline() returns "" at the end of the file
            line = files[i].readline()
            if line:
                heapq.heappush(heap, (int(line), i))
        out.writelines(buf)
    for f in files:
        f.close()


# ==================== follow-up 4 ====================
# smallest range covering all lists (LC 632) -> same heap + cur max; advance the min

# the heap holds one value of every list; the range is [heap min, cur max]. Moving the
# min forward is the only way the range can shrink. Lists are non-empty
# T: O(N log k), S: O(k)
def smallest_range(lists):
    # (value, list idx, position in that list)
    heap = []
    cur_max = lists[0][0]
    for i in range(len(lists)):
        heapq.heappush(heap, (lists[i][0], i, 0))
        cur_max = max(cur_max, lists[i][0])
    best = [heap[0][0], cur_max]
    while True:
        val, i, pos = heapq.heappop(heap)
        if cur_max - val < best[1] - best[0]:
            best = [val, cur_max]
        # list i has no more values: every later range would miss list i
        if pos + 1 == len(lists[i]):
            return best
        nxt = lists[i][pos + 1]
        heapq.heappush(heap, (nxt, i, pos + 1))
        cur_max = max(cur_max, nxt)


# ==================== tests ====================

# one linked list per row
def build_lists(rows):
    heads = []
    for row in rows:
        dummy = ListNode(0)
        tail = dummy
        for v in row:
            tail.next = ListNode(v)
            tail = tail.next
        heads.append(dummy.next)
    return heads


def to_values(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def test(label, rows, want):
    by_heap = to_values(merge_k_lists(build_lists(rows)))
    by_divide = to_values(merge_k_lists_divide(build_lists(rows)))
    ok = by_heap == want and by_divide == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("three-lists", [[1, 4], [2, 3], [0, 5]], [0, 1, 2, 3, 4, 5])
    test("dups", [[1, 1], [1]], [1, 1, 1])
    test("empty-list", [[1], []], [1])
    test("uneven", [[1], [0, 2, 3]], [0, 1, 2, 3])
    test("single-list", [[2, 6, 9]], [2, 6, 9])
    test("only-empty", [[]], [])
    test("no-lists", [], [])


main()

# follow-up:
# 1. merge two sorted lists (LC 21) -> merge_two above: dummy head, take the smaller head
# 2. k sorted arrays / iterators -> same heap with (value, source idx, position)
# 3. inputs too big for memory -> heap over k file readers, write the output in chunks
# 4. smallest range covering all lists (LC 632) -> same heap + cur max; advance the min
