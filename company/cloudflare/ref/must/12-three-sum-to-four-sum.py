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


# ==================== follow-up 1 ====================
# any k (k-sum) -> recursion: fix one value per level, two pointers when 2 are left;
# three_sum(nums) = k_sum(nums, 3, 0), four_sum(nums, target) = k_sum(nums, 4, target)

# T: O(n^(k - 1)), S: O(k) for the recursion besides the sort and the output
def k_sum(nums, k, target):
    nums = sorted(nums)
    res = []
    # values fixed on the levels above
    path = []

    # all unique tuples of count values in nums[start:] that sum to need
    def dfs(start, count, need):
        if count == 2:
            lo = start
            hi = len(nums) - 1
            while lo < hi:
                total = nums[lo] + nums[hi]
                if total < need:
                    lo += 1
                elif total > need:
                    hi -= 1
                else:
                    res.append(path + [nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
            return
        for pos in range(start, len(nums) - count + 1):
            # the same value at this level gives the same tuples
            if pos > start and nums[pos] == nums[pos - 1]:
                continue
            path.append(nums[pos])
            dfs(pos + 1, count - 1, need - nums[pos])
            path.pop()

    dfs(0, k, target)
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
