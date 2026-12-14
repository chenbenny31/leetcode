# LC 239 Sliding Window Maximum (Hard) — monotonic decreasing deque
# window of size k slides over nums one step at a time; return max of each window
#
# clarify:
# k range -> 1 <= k <= n
# empty nums -> empty result
# dups -> ok, an equal older value is popped too
# negative values -> ok

import heapq
from collections import deque


# core idea: deque of window positions with decreasing values; front = max; a new value
# pops every smaller-or-equal one behind it
# T: O(n), S: O(k) - each position pushed and popped once
def max_sliding_window(nums, k):
    # positions in window, values strictly decreasing front to back
    q = deque()
    result = []
    for i in range(len(nums)):
        # front position has left the window
        if q and q[0] <= i - k:
            q.popleft()
        # smaller older value can never be max while nums[i] is in window
        while q and nums[q[-1]] <= nums[i]:
            q.pop()
        q.append(i)
        if i >= k - 1:
            result.append(nums[q[0]])
    return result


# ==================== follow-up 1 ====================
# simpler first answer -> max-heap of (value, pos), pop top while stale

# T: O(n log n), S: O(n)
def max_sliding_window_heap(nums, k):
    # (-value, pos); may still hold values that left the window
    heap = []
    result = []
    for i in range(len(nums)):
        heapq.heappush(heap, (-nums[i], i))
        if i >= k - 1:
            while heap[0][1] <= i - k:
                heapq.heappop(heap)
            result.append(-heap[0][0])
    return result


# ==================== follow-up 2 ====================
# longest subarray, max - min <= limit (LC 1438) -> max and min deques, shrink left

# T: O(n), S: O(n)
def longest_within_limit(nums, limit):
    # positions, values decreasing / increasing front to back
    max_q = deque()
    min_q = deque()
    best = 0
    left = 0
    for right in range(len(nums)):
        while max_q and nums[max_q[-1]] <= nums[right]:
            max_q.pop()
        max_q.append(right)
        while min_q and nums[min_q[-1]] >= nums[right]:
            min_q.pop()
        min_q.append(right)

        while nums[max_q[0]] - nums[min_q[0]] > limit:
            left += 1
            if max_q[0] < left:
                max_q.popleft()
            if min_q[0] < left:
                min_q.popleft()
        best = max(best, right - left + 1)
    return best


# ==================== tests ====================


def test(label, nums, k, want):
    ok = max_sliding_window(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("max-expires", [4, 2, 12, 3], 2, [4, 12, 12])
    test("decreasing", [5, 3, 1], 2, [5, 3])
    test("dups", [2, 2, 1], 2, [2, 2])
    test("k-equals-n", [1, 3, 2], 3, [3])


main()

# follow-up:
# 1. simpler first answer -> max-heap of (value, pos), pop top while stale
# 2. longest subarray, max - min <= limit (LC 1438) -> max and min deques, shrink left
# 3. O(n) without a deque -> blocks of k: max from block start and to block end per pos
# 4. peak temperature over span -> expire timestamps <= now - span instead of indices
