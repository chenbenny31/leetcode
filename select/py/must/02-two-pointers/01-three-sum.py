# LC 15 3Sum (Medium) — sort, fix one, two pointers
# return every unique triplet [a, b, c] of values at different idxs with a + b + c == 0
#
# clarify:
# unique -> by values: [-1, 0, 1] once even if values repeat
# order -> each triplet ascending; triplets in any order (the test sorts)
# fewer than 3 nums -> []


# core idea: sort; fix nums[i] and find pairs summing to -nums[i] with two pointers;
# skip equal values for i and after each found pair, so no triplet repeats
# T: O(n^2), S: O(n) for the sorted copy
def three_sum(nums):
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        lo = i + 1
        hi = n - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                out.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
    return out


# ==================== follow-up 1 ====================
# closest sum to target (LC 16) -> same loop, keep the best abs(total - target)

# LC 16: the sum of three values closest to target; T: O(n^2), S: O(1)
def three_sum_closest(nums, target):
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        lo = i + 1
        hi = len(nums) - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if abs(total - target) < abs(best - target):
                best = total
            if total < target:
                lo += 1
            elif total > target:
                hi -= 1
            else:
                return total
    return best


# ==================== follow-up 2 ====================
# 4sum / k-sum (LC 18) -> recurse, one fixed value per level; O(n^(k - 1))

# fix one value per level, two pointers when 2 are left; C++ needs long long for need
# T: O(n^(k - 1)), S: O(k) besides the sorted copy and the output
def k_sum(nums, k, target):
    nums = sorted(nums)
    n = len(nums)
    out = []
    # values fixed on the levels above
    path = []

    # every unique group of cnt values in nums[start..n-1] that sums to need
    def dfs(start, cnt, need):
        if cnt == 2:
            lo = start
            hi = n - 1
            while lo < hi:
                total = nums[lo] + nums[hi]
                if total < need:
                    lo += 1
                elif total > need:
                    hi -= 1
                else:
                    out.append(path + [nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
            return
        for i in range(start, n - cnt + 1):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1, cnt - 1, need - nums[i])
            path.pop()

    dfs(0, k, target)
    return out


# ==================== follow-up 3 ====================
# count triplets with sum < target (LC 259) -> when total < target, add hi - lo

# LC 259: num of idx triplets i < j < k with a sum below target
def three_sum_smaller(nums, target):
    nums = sorted(nums)
    count = 0
    for i in range(len(nums) - 2):
        lo = i + 1
        hi = len(nums) - 1
        while lo < hi:
            if nums[i] + nums[lo] + nums[hi] < target:
                # every hi' in (lo, hi] is smaller still, so all of them work with lo
                count += hi - lo
                lo += 1
            else:
                hi -= 1
    return count


# ==================== tests ====================


def main():
    print("too-short", three_sum([0, 0]))
    print("none", three_sum([1, 2, 3]))
    print("one", three_sum([-1, 0, 1]))
    print("zeros-once", three_sum([0, 0, 0, 0]))
    print("dup-in-triplet", three_sum([-1, -1, 2]))
    print("dup-fixed-skipped", three_sum([-1, -1, 0, 1]))
    print("two-triplets", three_sum([-2, 0, 1, 1, 2]))


main()

# follow-up:
# 1. closest sum to target (LC 16) -> same loop, keep the best abs(total - target)
# 2. 4sum / k-sum (LC 18) -> recurse, one fixed value per level; O(n^(k - 1))
# 3. count triplets with sum < target (LC 259) -> when total < target, add hi - lo
