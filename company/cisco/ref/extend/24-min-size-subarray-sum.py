# 24 · Minimum Size Subarray Sum (extends must/03, Medium) — LC 209, shrink while valid
# nums are all positive; return the min len of a contiguous subarray with sum >= target,
# 0 if there is none
#
# clarify:
# all positive -> yes; zero or negative values break the window (LC 862)
# no valid subarray -> 0
# return -> the len, not the subarray


# core idea: positive values, so moving r right raises the sum and moving left right
# lowers it; for each r, shrink while the window still reaches target
# T: O(n), S: O(1)
def min_sub_array_len(target, nums):
    n = len(nums)
    # n + 1 = no valid window yet
    best = n + 1
    # sum of nums[left..r]
    total = 0
    left = 0
    for r in range(n):
        total += nums[r]
        while total >= target:
            best = min(best, r - left + 1)
            total -= nums[left]
            left += 1
    if best == n + 1:
        return 0
    return best


def test(label, target, nums, want):
    print(label, "PASS" if min_sub_array_len(target, nums) == want else "FAIL")


def main():
    test("empty", 1, [], 0)
    test("one-element", 4, [1, 1, 4], 1)
    test("pair", 5, [1, 4, 1], 2)
    test("exactly-target", 3, [1, 2], 2)
    test("whole-array", 6, [1, 2, 3], 3)
    test("impossible", 10, [1, 2, 3], 0)
    test("shorter-later", 7, [2, 3, 1, 2, 4, 3], 2)


main()

# follow-up:
# 1. longest window instead (must/03) -> shrink only while invalid, record after
# 2. return the subarray -> keep best_start = left when best improves
# 3. O(n log n) version -> prefix sums increase; bisect the first end for each start
# 4. negatives allowed (LC 862) -> window fails; monotonic deque of prefix idx
