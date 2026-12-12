"""
return the k most freq vals, in any order

clarify:
    on tie -> assume ans uniq
    k <= num of uniq -> ok
    any order, test need sorted
"""

import heapq
from collections import Counter

# count and keep a min-heap of (cnt, val) of size k
# remove min-cnt of vals so remain are top-cnt
# T: O(nlogk), S: O(n)
def top_k_frequent(nums, k):
    counter = Counter(nums)
    heap = []  # min-heap, top by (cnt, val)
    for val, cnt in counter.items():
        heapq.heappush(heap, (cnt, val))
        if len(heap) > k:
            heapq.heappop(heap)
    return [val for _, val in heap]

def main():
    print("one", top_k_frequent([1], 1))
    print("clear-top", top_k_frequent([1, 1, 2], 1))
    print("k-is-all", top_k_frequent([1, 2], 2))
    print("top-two", top_k_frequent([1, 1, 1, 2, 2, 3], 2))
    print("negative", top_k_frequent([-1, -1, 2], 1))


main()
