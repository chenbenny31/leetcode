# problem:
# LC 3644 Maximum K to Sort a Permutation
# Maximize k when swaps require the bitwise AND of the two values to equal k

# clarify:
# already sorted -> return zero

# design:
# AND of the values with nums[i] != i; else 0


# T: O(n), S: O(1)
def sort_permutation(nums):
    # -1 = all ones, the neutral value of AND
    k = -1
    for i in range(len(nums)):
        if nums[i] != i:
            k &= nums[i]
    if k == -1:
        return 0
    return k


def test(label, nums, want):
    ok = sort_permutation(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("swap", [0, 1, 3, 2], 2)
    test("sorted", [0, 1], 0)


main()


# follow-up:
# 1. construct swaps -> use the value k as an intermediate
# 2. related problem -> bit-math-matrix/must/bit-ops.py
