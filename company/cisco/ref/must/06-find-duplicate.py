# 06 · Find the Duplicate Number (Cisco onsite 2026-09, Medium) — LC 287
# nums has n + 1 integers in [1, n]. Exactly one value repeats, possibly many times.
# Return the duplicate without modifying nums and with O(1) extra space.


# core idea: follow nums[idx] as the next link; the cycle entry is the duplicate
# T: O(n), S: O(1)
def find_duplicate(nums):
    slow = nums[0]
    fast = nums[nums[0]]
    while slow != fast:
        slow = nums[slow]
        fast = nums[nums[fast]]

    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


# Binary search on the value using pigeonhole counts. T: O(n log n), S: O(1)
def find_duplicate_binary(nums):
    low = 1
    high = len(nums) - 1
    while low < high:
        mid = (low + high) // 2
        count = 0
        for number in nums:
            if number <= mid:
                count += 1
        if count > mid:
            high = mid
        else:
            low = mid + 1
    return low


def test(label, nums, want):
    original = nums[:]
    got = find_duplicate(nums)
    print(label, "PASS" if got == want and nums == original else "FAIL")


def main():
    test("smallest-array", [1, 1], 1)
    test("duplicate-at-end", [1, 2, 3, 3], 3)
    test("duplicate-at-start", [2, 2, 1], 2)
    test("all-same", [3, 3, 3, 3], 3)


main()

# follow-up:
# 1. binary search on values -> count nums <= mid, use the left half if count > mid
