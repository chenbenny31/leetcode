# problem:
# LC 977 Squares of a Sorted Array
# Return sorted squares of a nondecreasing array

# clarify:
# negative values -> allowed

# design:
# ptrs at both ends, larger square to the back


# T: O(n), S: O(n)
def sorted_squares(nums):
    n = len(nums)
    out = [0] * n
    left = 0
    right = n - 1
    for write in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            out[write] = nums[left] * nums[left]
            left += 1
        else:
            out[write] = nums[right] * nums[right]
            right -= 1
    return out


def test(label, nums, want):
    ok = sorted_squares(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [-3, 0, 2], [0, 4, 9])
    test("tie", [-1, 1], [1, 1])


main()


# follow-up:
# 1. absolute values -> compare magnitudes without squaring
# 2. related problem -> two-pointers/must/merge-sorted-array.py
