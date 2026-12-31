# problem:
# LC 16 3Sum Closest (Medium)
# return the sum of 3 nums (distinct idx) that is closest to target

# clarify:
# fewer than 3 nums -> assume n >= 3
# two sums equally close -> assume the answer is unique
# may modify input? -> sort a copy here

# design:
# sort + fix one + two pointers
# sort, fix one number and move two pointers to minimize the absolute difference


# T: O(n^2), S: O(n) for sorting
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


def test(label, nums, target, want):
    got = three_sum_closest(nums, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("near", [-1, 2, 1, -4], 1, 2)
    test("exact", [1, 2, 3, 4], 6, 6)
    test("target-below-all", [5, 6, 7, 8], 0, 18)


main()


# follow-up:
# 1. exact triplets -> skip duplicates after each match
# 2. related problem -> two-pointers/must/three-sum.py
