# LC 209 Minimum Size Subarray Sum (Medium) — variable window, shrink while valid
# nums all positive; return min len of contiguous subarray with sum >= target, 0 if none
#
# clarify:
# all positive? -> yes; zero / negative breaks the window (LC 862)
# overflow -> assume sum fits in int
# no valid subarray -> 0
# return -> len, not the subarray

from collections import deque


# core idea: positive values -> right++ raises sum, left++ lowers it; for each right,
# shrink while the window still reaches target
# T: O(n), S: O(1)
def min_sub_array_len(target, nums):
    n = len(nums)
    # n + 1 = no valid window yet
    best = n + 1
    # sum of nums[left..right]
    total = 0
    left = 0
    for right in range(n):
        total += nums[right]
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    if best == n + 1:
        return 0
    return best


# first pos i with nums[i] >= val; len(nums) if none
def lower_bound(nums, val):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < val:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ==================== follow-up 1 ====================
# O(n log n) version -> prefix sums increase; binary search the first end per start

# T: O(n log n), S: O(n)
def min_sub_array_len_prefix(target, nums):
    n = len(nums)
    # prefix[i] = sum of nums[0..i-1], strictly increasing
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    best = n + 1
    for start in range(n):
        end = lower_bound(prefix, prefix[start] + target)
        if end <= n:
            best = min(best, end - start)
    if best == n + 1:
        return 0
    return best


# ==================== follow-up 2 ====================
# negatives allowed (LC 862) -> window fails; monotonic deque of prefix positions

# shortest subarray with sum >= target, 0 if none here (LC 862 wants -1)
# T: O(n), S: O(n)
def shortest_subarray(nums, target):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    # starts still useful, their prefix values increasing front to back
    q = deque()
    best = n + 1
    for end in range(n + 1):
        # the front start is done: a later end only gives a longer subarray
        while q and prefix[end] - prefix[q[0]] >= target:
            best = min(best, end - q.popleft())
        # a later start with a smaller prefix beats the ones behind it
        while q and prefix[q[-1]] >= prefix[end]:
            q.pop()
        q.append(end)
    if best == n + 1:
        return 0
    return best


# ==================== tests ====================


def test(label, target, nums, want):
    ok = min_sub_array_len(target, nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("pair", 5, [1, 4, 1], 2)
    test("one-element", 4, [1, 1, 4], 1)
    test("whole-array", 6, [1, 2, 3], 3)
    test("impossible", 10, [1, 2, 3], 0)


main()

# follow-up:
# 1. O(n log n) version -> prefix sums increase; binary search the first end per start
# 2. negatives allowed (LC 862) -> window fails; monotonic deque of prefix positions
# 3. longest with sum <= target -> shrink while sum > target, record after the shrink
# 4. cnt subarrays with sum == k -> prefix counts; 01-arrays-hashing/02-subarray-sum-k
