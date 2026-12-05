# 12 · 3Sum, then 4Sum (Cloudflare phone screen, 2024-07) — LC 15, LC 18
# part 1: all unique triplets of nums that sum to 0
# part 2 (the extension asked live): all unique quadruplets that sum to target
#
# clarify:
# unique -> by values: [-1, 0, 1] appears once even if nums repeats those values
# one element used twice -> no, k different indexes
# order of the output -> any; each group ascending here, the tests sort the groups
# fewer than k numbers -> []


# core idea: sort; fix one value per level and skip its repeats, and the last two
# values come from two pointers closing in from both ends
# T: O(n^(k-1)), S: O(k) besides the output
def k_sum(nums, k, target):
    nums = sorted(nums)
    res = []
    # path = values fixed so far, in ascending order
    path = []

    # adds to res every way to pick `left` values from nums[start:] that sum to need
    def dfs(start, left, need):
        if left == 2:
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

        for idx in range(start, len(nums) - left + 1):
            # same value at the same level gives the same groups again
            if idx > start and nums[idx] == nums[idx - 1]:
                continue
            path.append(nums[idx])
            dfs(idx + 1, left - 1, need - nums[idx])
            path.pop()

    dfs(0, k, target)
    return res


def three_sum(nums):
    return k_sum(nums, 3, 0)


def four_sum(nums, target):
    return k_sum(nums, 4, target)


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

# follow-up:
# 1. count only -> same loops, add 1 instead of appending
# 2. prune -> stop a level when nums[idx] * left > need; skip when nums[-1] * left < need
# 3. 4Sum in O(n^2) time -> dict pair sum -> pairs of indexes; dedup is the hard part
# 4. C++ / Go -> the sum of four ints can overflow 32 bits, use 64-bit
# 5. closest sum (LC 16) -> track the smallest abs(total - need) in the two-pointer loop
# 6. 4Sum II, four arrays (LC 454) -> Counter of a + b, then look up -(c + d)
