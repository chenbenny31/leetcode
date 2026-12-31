# problem:
# LC 31 Next Permutation (Medium)
# rearrange nums in place into the next lexicographic permutation

# clarify:
# already the largest -> wraps to ascending order
# dup values -> ok, both scans step over equal ones
# empty nums -> assumed not to happen (len >= 1)
# extra space -> O(1), in place

# design:
# find the last dip
# find the drop from the right, swap, reverse the tail


# LC 31: in place; the last permutation wraps to the first
# T: O(n), S: O(1)
def next_permutation(nums):
    # the rightmost i with nums[i] < nums[i + 1]; right of i nothing increases
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        # the rightmost value larger than nums[i] is the smallest such value
        j = len(nums) - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    # the tail is in decreasing order; reversing it makes it the smallest
    left = i + 1
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


def test(label, nums, want):
    next_permutation(nums)
    got = nums
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", [1, 2, 3], [1, 3, 2])
    test("wrap-around", [3, 2, 1], [1, 2, 3])
    test("duplicates", [1, 1, 5], [1, 5, 1])
    test("reverse-suffix", [1, 3, 2], [2, 1, 3])
    test("skip-suffix", [1, 3, 2, 1], [2, 1, 1, 3])


main()


# follow-up:
# 1. previous permutation -> reverse both comparisons
# 2. related problem -> backtracking/must/permutations.py
