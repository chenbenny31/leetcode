# problem:
# LC 260 Single Number III (Medium)
# the two elements appearing once (others twice), in O(n) time and O(1) space

# clarify:
# others -> assumed to appear exactly twice
# output order -> any, the test sorts it
# negatives and INT_MIN -> handled in unsigned

# design:
# XOR split by one bit
# xor all; split by the lowest set bit, xor each group


# C++: take the low bit of an unsigned, -INT_MIN overflows
# T: O(n), S: O(1)
def two_singles(nums):
    both = 0
    for num in nums:
        both ^= num
    # a bit where the two singles differ
    low = both & -both
    first = 0
    second = 0
    for num in nums:
        if num & low:
            first ^= num
        else:
            second ^= num
    return [first, second]


def test(label, nums, want):
    got = two_singles(nums)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [4, 1, 6, 4, 9, 6], [1, 9])
    test("negative", [-2, 3, 3, 8, 8, 5], [-2, 5])
    test("int-min", [-2147483648, 0, 5, 5], [-2147483648, 0])


main()


# follow-up:
# 1. one unique value -> XOR the entire array
# 2. related problem -> bit-math-matrix/must/single-number.py
