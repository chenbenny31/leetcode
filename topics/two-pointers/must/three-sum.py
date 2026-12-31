# problem:
# LC 15 3Sum (Medium)
# return every unique triplet [a, b, c] of values at different idxs with a + b + c == 0

# clarify:
# unique -> by values: [-1, 0, 1] once even if values repeat
# order -> each triplet ascending; triplets in any order (the test sorts)
# fewer than 3 nums -> []

# design:
# sort, fix one, two pointers
# sort; fix nums[i] and find pairs summing to -nums[i] with two pointers; skip equal
# values for i and after each found pair, so no triplet repeats


# T: O(n^2), S: O(n) for the sorted copy
def three_sum(nums):
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left = i + 1
        right = n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                out.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
    return out


def test(label, nums, want):
    ok = three_sum(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("short", [0, 0], [])
    test("positive", [1, 2, 3], [])
    test("basic", [-1, 0, 1], [[-1, 0, 1]])
    test("zeros", [0, 0, 0, 0], [[0, 0, 0]])
    test("pair", [-1, -1, 2], [[-1, -1, 2]])
    test("repeated", [-1, -1, 0, 1], [[-1, 0, 1]])
    test("multiple", [-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]])
    test("duplicate", [-2, 1, 1, 1, 3], [[-2, 1, 1]])


main()


# ==================== follow-up 1 ====================
# standalone: two-pointers/extend/three-sum-closest.py
# closest sum to target (LC 16) -> same loop, keep the best abs(total - target)

# LC 16: the sum of three values closest to target; T: O(n^2), S: O(1)
def three_sum_closest(nums, target):
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        left = i + 1
        right = len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if abs(total - target) < abs(best - target):
                best = total
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return total
    return best


# ==================== follow-up 2 ====================
# standalone: two-pointers/extend/four-sum.py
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


# ==================== follow-up 3 ====================
# standalone: two-pointers/extend/three-sum-smaller.py
# count triplets with sum < target (LC 259) -> when total < target, add right - left

# LC 259: num of idx triplets i < j < k with a sum below target
def three_sum_smaller(nums, target):
    nums = sorted(nums)
    count = 0
    for i in range(len(nums) - 2):
        left = i + 1
        right = len(nums) - 1
        while left < right:
            if nums[i] + nums[left] + nums[right] < target:
                # all indices in (left, right] work with left
                count += right - left
                left += 1
            else:
                right -= 1
    return count
