# problem:
# LC 259 Three Sum Smaller
# Count index triples with sum strictly less than target

# clarify:
# duplicates -> distinct index triples count

# design:
# when total < target, add right - left


# LC 259: num of idx triplets i < j < k with a sum below target
# T: O(n^2), S: O(n)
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


def test(label, nums, target, want):
    ok = three_sum_smaller(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("triplets", [1, 2, 3, 4], 8, 2)
    test("equal-limit", [1, 1, 1], 3, 0)


main()


# follow-up:
# 1. inclusive bound -> accept equality in the pointer test
# 2. related problem -> two-pointers/must/three-sum.py
