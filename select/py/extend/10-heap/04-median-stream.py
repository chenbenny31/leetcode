# LC 295 Find Median from Data Stream (Hard) — two heaps: lower half / upper half
# addNum(num) adds a stream val; findMedian() = the median so far
#
# clarify:
# even count -> mean of the two middle vals
# findMedian before any addNum -> assume never
# val range -> two middles can overflow int in C++, add as double
# dup -> ok
# num of calls -> ~5e4, so O(log n) add, O(1) median

import heapq


# core idea: max-heap low = smaller half, min-heap high = larger half; median on the tops;
# invariant: len(low) == len(high) or one more
# T: O(log n) addNum, O(1) findMedian, S: O(n)
class MedianFinder:
    def __init__(self):
        # smaller half as negated vals; holds the extra val when the count is odd
        self.low = []
        # min-heap: larger half
        self.high = []

    def addNum(self, num):
        # route through low so every val in low <= every val in high
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def findMedian(self):
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2.0


# ==================== follow-up 1 ====================
# remove a val, keeping the heaps -> lazy deletion: delayed counts + live size per half

# remove needs a val that is present. O(log n) amortized per op
class RemovableMedian:
    def __init__(self):
        self.low = []
        self.high = []
        # delayed[val] = copies removed but still inside a heap
        self.delayed = {}
        # live vals in each half
        self.low_size = 0
        self.high_size = 0

    # drop removed vals from the top; sign is -1 for low, 1 for high
    def prune(self, heap, sign):
        while heap:
            val = sign * heap[0]
            if self.delayed.get(val, 0) == 0:
                break
            self.delayed[val] -= 1
            heapq.heappop(heap)

    def rebalance(self):
        if self.low_size > self.high_size + 1:
            heapq.heappush(self.high, -heapq.heappop(self.low))
            self.low_size -= 1
            self.high_size += 1
            self.prune(self.low, -1)
        elif self.low_size < self.high_size:
            heapq.heappush(self.low, -heapq.heappop(self.high))
            self.low_size += 1
            self.high_size -= 1
            self.prune(self.high, 1)

    def add(self, num):
        if self.low_size == 0 or num <= -self.low[0]:
            heapq.heappush(self.low, -num)
            self.low_size += 1
        else:
            heapq.heappush(self.high, num)
            self.high_size += 1
        self.rebalance()

    def remove(self, num):
        self.delayed[num] = self.delayed.get(num, 0) + 1
        if num <= -self.low[0]:
            self.low_size -= 1
            if num == -self.low[0]:
                self.prune(self.low, -1)
        else:
            self.high_size -= 1
            if num == self.high[0]:
                self.prune(self.high, 1)
        self.rebalance()

    def median(self):
        if self.low_size > self.high_size:
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2.0


# ==================== follow-up 2 ====================
# sliding window median (LC 480) -> follow-up 1: add the new val, remove the old one

# C++ can use two multisets. T: O(n log n), S: O(n)
def median_sliding_window(nums, k):
    window = RemovableMedian()
    out = []
    for i in range(len(nums)):
        window.add(nums[i])
        if i >= k:
            window.remove(nums[i - k])
        if i >= k - 1:
            out.append(window.median())
    return out


# ==================== follow-up 3 ====================
# all vals in [0, 100] -> cnt[val] buckets; findMedian walks to the middle rank, O(100)

# O(1) addNum, S: O(1)
class BucketMedian:
    def __init__(self):
        # cnt[val] = copies of val seen
        self.cnt = [0] * 101
        self.total = 0

    def addNum(self, num):
        self.cnt[num] += 1
        self.total += 1

    # the val at 0-based rank in sorted order
    def at(self, rank):
        seen = 0
        for val in range(101):
            seen += self.cnt[val]
            if seen > rank:
                return val
        return -1

    def findMedian(self):
        return (self.at((self.total - 1) // 2) + self.at(self.total // 2)) / 2.0


# ==================== follow-up 4 ====================
# 99% of vals in [0, 100] -> buckets + sorted lists for the rare outliers below / above

def lower_bound(nums, x):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


# int vals; C++ uses multisets for the outliers, a list insert here is O(outliers)
class OutlierMedian:
    def __init__(self):
        self.cnt = [0] * 101
        # num of vals in the buckets
        self.mid_total = 0
        # sorted outliers
        self.below = []
        self.above = []

    def addNum(self, num):
        if num < 0:
            self.below.insert(lower_bound(self.below, num), num)
        elif num > 100:
            self.above.insert(lower_bound(self.above, num), num)
        else:
            self.cnt[num] += 1
            self.mid_total += 1

    def at(self, rank):
        if rank < len(self.below):
            return self.below[rank]
        rank -= len(self.below)
        if rank >= self.mid_total:
            return self.above[rank - self.mid_total]
        seen = 0
        for val in range(101):
            seen += self.cnt[val]
            if seen > rank:
                return val
        return -1

    def findMedian(self):
        total = len(self.below) + self.mid_total + len(self.above)
        return (self.at((total - 1) // 2) + self.at(total // 2)) / 2.0


# ==================== tests ====================


def main():
    finder = MedianFinder()
    finder.addNum(5)
    print("one-5.0", finder.findMedian())
    finder.addNum(-2)
    print("even-negative-1.5", finder.findMedian())
    finder.addNum(9)
    print("odd-5.0", finder.findMedian())
    big = MedianFinder()
    big.addNum(2147483647)
    big.addNum(2147483646)
    print("big-values-2147483646.5", big.findMedian())


main()

# follow-up:
# 1. remove a val, keeping the heaps -> lazy deletion: delayed counts + live size per half
# 2. sliding window median (LC 480) -> follow-up 1: add the new val, remove the old one
# 3. all vals in [0, 100] -> cnt[val] buckets; findMedian walks to the middle rank, O(100)
# 4. 99% of vals in [0, 100] -> buckets + sorted lists for the rare outliers below / above
# 5. arbitrary k-th smallest query -> order-statistic tree, or lower multiset of exactly k
