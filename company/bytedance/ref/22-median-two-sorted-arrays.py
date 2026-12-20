# 22 · LC 4 Median of Two Sorted Arrays (Hard) — kth smallest, drop k // 2 per step
# Adapted from select/py/extend/04-binary-search/06-median-two-sorted-arrays.py
# ByteDance evidence: AI Infra campus (xhs [4])
# return the median of sorted arrays a and b in O(log(m + n))
#
# clarify:
# total size -> m + n >= 1; either array may be empty
# even total -> average of the two middle values, a float
# dups -> ok, within and across arrays

import heapq


# kth smallest (1-based) of a and b: compare the next rank // 2 elements of each array;
# the block whose last element is smaller lies entirely below the answer, so drop it and
# look for a smaller rank. T: O(log k), S: O(1)
def kth_smallest(a, b, k):
    len_a = len(a)
    len_b = len(b)
    # a[start_a..] and b[start_b..] are still in play
    start_a = 0
    start_b = 0
    # rank of the answer among the elements still in play
    rank = k
    while start_a < len_a and start_b < len_b and rank > 1:
        # block sizes: rank // 2 each, fewer if the array runs out
        take_a = min(rank // 2, len_a - start_a)
        take_b = min(rank // 2, len_b - start_b)
        last_a = a[start_a + take_a - 1]
        last_b = b[start_b + take_b - 1]
        if last_a <= last_b:
            start_a += take_a
            rank -= take_a
        else:
            start_b += take_b
            rank -= take_b

    # one array is used up: the answer sits directly in the other
    if start_a == len_a:
        return b[start_b + rank - 1]
    if start_b == len_b:
        return a[start_a + rank - 1]
    # rank == 1: the smaller of the two heads
    return min(a[start_a], b[start_b])


# core idea: median = average of the ((n+1)//2)-th and ((n+2)//2)-th smallest (the same
# one when n is odd)
# T: O(log(m + n)), S: O(1)
def find_median_sorted_arrays(a, b):
    n = len(a) + len(b)
    lower = kth_smallest(a, b, (n + 1) // 2)
    upper = kth_smallest(a, b, (n + 2) // 2)
    return (lower + upper) / 2.0


# ==================== tests ====================


def test(label, a, b, want):
    ok = find_median_sorted_arrays(a, b) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("odd-total", [1, 4, 7], [2, 3], 3.0)
    test("even-total", [1, 5], [2, 8], 3.5)
    test("one-empty", [], [1, 2, 3, 4], 2.5)
    test("short-runs-out", [1], [2, 3, 4, 5, 6], 3.5)


main()


# ==================== follow-up 1 ====================
# O(log min(m, n)) -> binary search the cut i in the shorter array, j = half - i

# the left part a[0..i) + b[0..j) holds half = (m + n + 1) // 2 values; the cut is valid
# when a[i-1] <= b[j] and b[j-1] <= a[i]. T: O(log min(m, n)), S: O(1)
def find_median_cut(a, b):
    if len(a) > len(b):
        a, b = b, a
    m = len(a)
    n = len(b)
    half = (m + n + 1) // 2
    # first i with a[i] >= b[j-1]; a smaller i takes too little from a
    lo = 0
    hi = m
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < b[half - mid - 1]:
            lo = mid + 1
        else:
            hi = mid
    i = lo
    j = half - i

    # C++: INT_MIN / INT_MAX for the missing neighbors
    left_max = float("-inf")
    if i > 0:
        left_max = a[i - 1]
    if j > 0:
        left_max = max(left_max, b[j - 1])
    if (m + n) % 2 == 1:
        return float(left_max)
    right_min = float("inf")
    if i < m:
        right_min = a[i]
    if j < n:
        right_min = min(right_min, b[j])
    return (left_max + right_min) / 2.0


# ==================== follow-up 2 ====================
# kth of K sorted arrays -> min-heap of (value, list_id, pos), pop k times

# 1-based k, at most the total size. T: O(K + k log K), S: O(K)
def kth_of_sorted_arrays(arrays, k):
    heap = []
    for list_id in range(len(arrays)):
        if arrays[list_id]:
            heapq.heappush(heap, (arrays[list_id][0], list_id, 0))
    for _ in range(k - 1):
        _, list_id, pos = heapq.heappop(heap)
        if pos + 1 < len(arrays[list_id]):
            heapq.heappush(heap, (arrays[list_id][pos + 1], list_id, pos + 1))
    return heap[0][0]

# follow-up:
# 3. baseline to say first -> merge walk up to the middle, O(m + n) time, O(1) space
