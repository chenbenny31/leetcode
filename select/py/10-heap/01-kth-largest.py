# LC 215 Kth Largest Element in an Array (Medium) — size-k min-heap
# return the k-th largest value in sorted order (duplicates count separately)
#
# clarify:
# duplicates -> counted: [2, 2, 1], k = 2 -> 2
# 1 <= k <= len(nums)

import heapq


# core idea: keep the k largest values seen so far in a min-heap; its top is the k-th
# largest
# T: O(n log k), S: O(k)
def find_kth_largest(nums, k):
    # the k largest so far; the smallest of them on top
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def test(label, nums, k, want):
    ok = find_kth_largest(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [5], 1, 5)
    test("largest", [1, 3, 2], 1, 3)
    test("smallest", [1, 3, 2], 3, 1)
    test("middle", [3, 2, 1, 5, 6, 4], 2, 5)
    test("duplicates", [2, 2, 1], 2, 2)
    test("negatives", [-1, -2], 1, -1)


main()

# follow-up:
# 1. quickselect -> partition around a random pivot, recurse on one side, O(n) average
# 2. stream (LC 703) -> keep the size-k heap between calls
# 3. k closest points (LC 973) -> max-heap of (-dist, x, y) of size k
