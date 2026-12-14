# LC 215 Kth Largest Element in an Array (Medium) — size-k min-heap
# return the k-th largest value in sorted order (duplicates count separately)
#
# clarify:
# duplicates -> counted: [2, 2, 1], k = 2 -> 2
# 1 <= k <= len(nums)

import heapq
import random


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


# ==================== follow-up 1 ====================
# quickselect -> partition around a random pivot, recurse on one side, O(n) average

# the k-th largest is the (n - k)-th smallest, 0-indexed. Partition nums[lo..hi] in
# place around a random pivot into < / == / > (Dutch flag), then keep only the part
# that holds the target idx. T: O(n) average, O(n^2) worst; S: O(1)
def find_kth_largest_select(nums, k):
    # work on a copy, so the caller's list keeps its order
    nums = nums[:]
    target = len(nums) - k
    lo = 0
    hi = len(nums) - 1
    while True:
        pivot = nums[random.randint(lo, hi)]
        # nums[lo..lt-1] < pivot, nums[lt..i-1] == pivot, nums[gt+1..hi] > pivot
        lt = lo
        i = lo
        gt = hi
        while i <= gt:
            if nums[i] < pivot:
                nums[lt], nums[i] = nums[i], nums[lt]
                lt += 1
                i += 1
            elif nums[i] > pivot:
                # the value swapped in from gt is not checked yet, so i stays
                nums[gt], nums[i] = nums[i], nums[gt]
                gt -= 1
            else:
                i += 1
        if target < lt:
            hi = lt - 1
        elif target > gt:
            lo = gt + 1
        else:
            return pivot


# ==================== follow-up 2 ====================
# stream (LC 703) -> keep the size-k heap between calls

# LC 703: the size-k heap lives between calls; T: O(log k) per add
class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        # the k largest so far, the smallest of them on top
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


# ==================== follow-up 3 ====================
# k closest points (LC 973) -> max-heap of (-dist, x, y) of size k

# LC 973: max-heap of the k closest so far as (-dist, x, y); squared dist, no sqrt
# T: O(n log k), S: O(k)
def k_closest(points, k):
    heap = []
    for x, y in points:
        heapq.heappush(heap, (-(x * x + y * y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    out = []
    for _, x, y in heap:
        out.append([x, y])
    return out


# ==================== follow-up 4 ====================
# values in a small range -> counting sort: counts[val - lo], walk down from hi

# T: O(n + R), S: O(R), R = max - min + 1
def find_kth_largest_counting(nums, k):
    lo = min(nums)
    hi = max(nums)
    # counts[val - lo] = num of times val appears
    counts = [0] * (hi - lo + 1)
    for val in nums:
        counts[val - lo] += 1
    # walk from the largest value until k nums are covered
    for val in range(hi, lo - 1, -1):
        k -= counts[val - lo]
        if k <= 0:
            return val
    return None


# ==================== tests ====================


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
# 4. values in a small range -> counting sort: counts[val - lo], walk down from hi
# 5. all in memory -> heapify the negated values, pop k times: O(n + k log n)
# 6. the top k, not only the k-th -> after quickselect they are nums[n - k:]
