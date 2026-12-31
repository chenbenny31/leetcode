# problem:
# LC 703 Kth Largest Element in a Stream (Easy)
# KthLargest(k, nums); add(val) appends val and returns the kth largest value so far

# clarify:
# dup values -> counted separately
# fewer than k values so far -> returns the smallest of them
# nums shorter than k or empty -> ok
# k -> assumed >= 1

# design:
# size-k min-heap
# keep the size-k heap between calls


import heapq


# T: O(log k) per add, S: O(k)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    stream = KthLargest(2, [4, 1])
    test("smaller", stream.add(3), 3)
    test("larger", stream.add(8), 4)


main()


# follow-up:
# 1. changing k -> store both sides of the rank in heaps
# 2. related problem -> heap/must/kth-largest.py
