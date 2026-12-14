"""
return uniq triplet of vals at diff idx with a + b + c == 0

clarify:
    uniq -> by vals
    order -> each triplet ascending, triplet in any
    less than 3 nums/none found -> []
"""

# sort, fix nums[i] and left/right from edge to center for pairs sum to -nums[i]
# skip equal val for i and skip dup vals for left/right
# T: O(n^2), S: O(1)
def three_sum(nums):
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:  # skip dup nums[i]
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
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
    return out

def test(label, nums, want):
    ok = sorted(three_sum(nums)) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("too-short", [0, 0], [])
    test("one", [-1, 0, 1], [[-1, 0, 1]])
    test("none", [1, 2, 3], [])
    test("zeros", [0, 0, 0, 0], [[0, 0, 0]])
    test("dup-in-triplet", [-1, -1, 2], [[-1, -1, 2]])
    test("dup-fixed-skipped", [-1, -1, 0, 1], [[-1, 0, 1]])
    test("two-triplets", [-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]])


main()

# closest sum to target -> keep best abs(total - target), T: O(n^2), S: O(1)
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

# 4-sum/k-sum, recurse to two-sum, T: O(n^(k-1)), S: O(k)
def k_sum(nums, k, target):
    nums = sorted(nums)
    n = len(nums)
    out = []
    path = []

    # every unq group of count valus in nums[start..n-1] sum to need
    def dfs(start, count, need):
        if count == 2:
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
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
        for i in range(start, n - count + 1):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1, count - 1, need - nums[i])
            path.pop()
            
    dfs(0, k, target)
    return out

# count triplets sum < target
def three_sum_smaller(nums, target):
    nums = sorted(nums)
    count = 0
    for i in range(len(nums) - 2):
        left = i + 1
        right = len(nums) - 1
        while left < right:
            if nums[i] + nums[left] + nums[right] < target:
                count += right - left  # (left, right] is small
                left += 1
            else:
                right -= 1
    return count
