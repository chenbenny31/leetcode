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


# ==================== follow-up 1 ====================
# buckets -> bucket[c] = values seen c times; scan c from n down, O(n)

# counts are 1..n, so bucket the values by count; T: O(n), S: O(n)
def top_k_frequent_buckets(nums, k):
    count = Counter(nums)
    # buckets[c] = values seen exactly c times
    buckets = [[] for _ in range(len(nums) + 1)]
    for value, c in count.items():
        buckets[c].append(value)
    out = []
    for c in range(len(nums), 0, -1):
        for value in buckets[c]:
            out.append(value)
            if len(out) == k:
                return out
    return out


# ==================== follow-up 3 ====================
# words, ties by word (LC 692) -> sort by (-c, word), take the first k

# LC 692: most frequent first, ties by word ascending; sort the distinct words by
# (-count, word) and take the first k. T: O(n log n), S: O(n). For O(n log k), a size-k
# heap needs a comparator that keeps the worse word on top (C++: priority_queue + cmp)
def top_k_words(words, k):
    # count[w] = num of times w appears
    count = {}
    for w in words:
        count[w] = count.get(w, 0) + 1
    order = sorted(count, key=lambda w: (-count[w], w))
    return order[:k]


# ==================== tests ====================


def main():
    print("one", top_k_frequent([1], 1))
    print("clear-top", top_k_frequent([1, 1, 2], 1))
    print("k-is-all", top_k_frequent([1, 2], 2))
    print("top-two", top_k_frequent([1, 1, 1, 2, 2, 3], 2))
    print("negative", top_k_frequent([-1, -1, 2], 1))


main()

# follow-up:
# 1. buckets -> bucket[c] = values seen c times; scan c from n down, O(n)
# 2. ordered by frequency -> sort count items by (-c, value)
# 3. words, ties by word (LC 692) -> sort by (-c, word), take the first k
