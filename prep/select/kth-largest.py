"""
return the kth largest val in sorted order

clarify:
    dup -> [2,2,1], k=2, -> 2
    1<=k<=len(nums)
"""

import heapq
import random

# keep the k largest val so far in min-heap with size-k, top is kth largest
# T: O(nlogk), S: O(k)
def find_kth_largest(nums, k):
    heap = []  # min-heap, top by min val
    for num in nums:
        heapq.heappush(heap, num)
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
