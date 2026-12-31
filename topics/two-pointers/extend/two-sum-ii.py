# problem:
# LC 167 Two Sum II - Input Array Is Sorted (Medium)
# numbers is sorted ascending; return the 1-based idx of the 2 nums adding up to target

# clarify:
# exactly one answer? -> yes; return [] if none anyway
# same element twice -> not allowed, left < right
# extra space -> O(1), so no hash map

# design:
# two pointers from both ends, O(1) space


# LC 167: nums sorted ascending; a small sum moves left up, a big one moves right down
# T: O(n), S: O(1)
def two_sum_sorted(nums, target):
    left = 0
    right = len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


def test(label, nums, target, want):
    got = two_sum_sorted(nums, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ends", [2, 7, 11, 15], 17, [1, 4])
    test("inner", [1, 3, 4, 9], 7, [2, 3])
    test("dup-negative", [-3, -3, 5], -6, [1, 2])
    test("none", [1, 2], 9, [])


main()


# follow-up:
# 1. unsorted input -> store earlier indices by value
# 2. related problem -> arrays-hashing/must/two-sum.py
