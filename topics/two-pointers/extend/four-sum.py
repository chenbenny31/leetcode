# problem:
# LC 18 4Sum (Medium)
# return all unique quadruplets of values (distinct idx) that sum to target

# clarify:
# dup quadruplets in output -> not allowed, skip equal values
# fewer than 4 nums -> empty
# output order -> any

# design:
# sort + fix two + two pointers
# recurse, one fixed value per level; O(n^(k - 1))


# fix one value per level, two pointers when 2 are left; C++ needs long long for need
# T: O(n^(k - 1)), S: O(n + k) plus output
def k_sum(nums, k, target):
    nums = sorted(nums)
    n = len(nums)
    out = []
    # values fixed on the levels above
    path = []

    # every unique group of cnt values in nums[start..n-1] that sums to need
    def dfs(start, cnt, need):
        if cnt == 2:
            left = start
            right = n - 1
            while left < right:
                total = nums[left] + nums[right]
                if total < need:
                    left += 1
                elif total > need:
                    right -= 1
                else:
                    out.append(path + [nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
            return
        for i in range(start, n - cnt + 1):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1, cnt - 1, need - nums[i])
            path.pop()

    dfs(0, k, target)
    return out


# T: O(n^3) for four values, S: O(n) plus output
def four_sum(nums, target):
    return k_sum(nums, 4, target)


def test(label, nums, target, want):
    got = four_sum(nums, target)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("basic", [1, 0, -1, 0, -2, 2], 0, [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    test("all-same", [2, 2, 2, 2, 2], 8, [[2, 2, 2, 2]])
    test("overflow", [1000000000, 1000000000, 1000000000, 1000000000], -294967296, [])
    test("too-few", [1, 2, 3], 6, [])
    test("duplicates", [0, 0, 1, 1, 1, 1, 2], 3, [[0, 0, 1, 2], [0, 1, 1, 1]])


main()


# follow-up:
# 1. k values -> reduce to a sorted two-pointer base case
# 2. kSum -> recurse, fix one value per level with dup skips; two pointers at k = 2
# 3. related problem -> two-pointers/must/three-sum.py
