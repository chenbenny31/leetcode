# problem:
# LC 480 Sliding Window Median (Hard)
# median of every window of size k (mean of the two middle values when k is even)

# clarify:
# even k -> mean as a double; halves are added, so no int overflow
# dup values -> only one copy is erased as it leaves the window
# k = 1 -> each element itself
# fewer than k elements -> []

# design:
# two heaps with lazy deletion
# balance two heaps and lazily discard values leaving the window


import heapq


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


# T: O(n log n), S: O(n)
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


def test(label, nums, k, want):
    got = median_sliding_window(nums, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("odd-window", [1, 4, 2, 3], 3, [2.0, 3.0])
    test("even-window", [1, 2, 3, 4], 2, [1.5, 2.5, 3.5])
    test("duplicates", [5, 5, 5, 1], 2, [5.0, 5.0, 3.0])
    test("overflow", [2147483647, 2147483647], 2, [2147483647.0])
    test("remove-high", [1, 4, 2, 3], 2, [2.5, 3, 2.5])


main()


# follow-up:
# 1. fixed small range -> update a frequency table on each slide
# 2. related problem -> heap/must/median-stream.py
