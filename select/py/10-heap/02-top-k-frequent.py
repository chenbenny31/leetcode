# LC 347 Top K Frequent Elements (Medium) — counts + size-k min-heap
# return the k most frequent values, in any order
#
# clarify:
# a tie at the k-th place -> LC says the answer is unique
# k <= num of distinct values -> yes
# order -> any, so the test sorts

import heapq
from collections import Counter


# core idea: count, then keep a min-heap of (count, value) of size k; its top is the
# weakest of the k kept, so a more frequent value pushes it out
# T: O(n log k), S: O(n)
def top_k_frequent(nums, k):
    count = Counter(nums)
    # (count, value) of the k most frequent so far; the smallest count on top
    heap = []
    for value, c in count.items():
        heapq.heappush(heap, (c, value))
        if len(heap) > k:
            heapq.heappop(heap)
    return [value for c, value in heap]


def test(label, nums, k, want):
    ok = sorted(top_k_frequent(nums, k)) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [1], 1, [1])
    test("clear-top", [1, 1, 2], 1, [1])
    test("k-is-all", [1, 2], 2, [1, 2])
    test("top-two", [1, 1, 1, 2, 2, 3], 2, [1, 2])
    test("negative", [-1, -1, 2], 1, [-1])


main()

# follow-up:
# 1. buckets -> bucket[c] = values seen c times; scan c from n down, O(n)
# 2. ordered by frequency -> sort count items by (-c, value)
# 3. words, ties by word (LC 692) -> sort by (-c, word), take the first k
