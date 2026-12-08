# 12 · 3Sum, then 4Sum (Cloudflare phone screen, 2024-07) — LC 15, LC 18
# part 1: all unique triplets of nums that sum to 0
# part 2, asked after part 1: all unique quadruplets that sum to target
#
# clarify:
# unique -> by values: [-1, 0, 1] appears once even if nums has repeats
# an index used twice -> no
# output order -> any


# core idea: sort; fix the first value and skip its repeats; find the other two with
# two pointers that close in from both ends
# T: O(n^2), S: O(1) besides the sort and the output
def three_sum(nums):
    nums = sorted(nums)
    res = []
    for first in range(len(nums) - 2):
        if first > 0 and nums[first] == nums[first - 1]:
            continue
        lo = first + 1
        hi = len(nums) - 1
        while lo < hi:
            total = nums[first] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                res.append([nums[first], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
    return res


# part 2: one more outer loop for the second value, the same skipping and two pointers
# T: O(n^3), S: O(1) besides the sort and the output
def four_sum(nums, target):
    nums = sorted(nums)
    n = len(nums)
    res = []
    for first in range(n - 3):
        if first > 0 and nums[first] == nums[first - 1]:
            continue
        for second in range(first + 1, n - 2):
            if second > first + 1 and nums[second] == nums[second - 1]:
                continue
            lo = second + 1
            hi = n - 1
            while lo < hi:
                total = nums[first] + nums[second] + nums[lo] + nums[hi]
                if total < target:
                    lo += 1
                elif total > target:
                    hi -= 1
                else:
                    res.append([nums[first], nums[second], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
    return res


def test(label, got, want):
    print(label, "PASS" if sorted(got) == sorted(want) else "FAIL")


def main():
    test("3sum-example", three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])
    test("3sum-all-zero", three_sum([0, 0, 0, 0]), [[0, 0, 0]])
    test("3sum-none", three_sum([1, 2, 3]), [])
    test("3sum-too-short", three_sum([0, 0]), [])
    want = [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    test("4sum-example", four_sum([1, 0, -1, 0, -2, 2], 0), want)
    test("4sum-all-same", four_sum([2, 2, 2, 2, 2], 8), [[2, 2, 2, 2]])
    test("4sum-nonzero-target", four_sum([1, 2, 3, 4, 5], 10), [[1, 2, 3, 4]])
    test("4sum-too-short", four_sum([1, 2, 3], 6), [])


main()
