# problem:
# LC 268 Missing Number (Easy)
# nums holds n distinct values from 0..n; return the one value of 0..n that is absent

# clarify:
# values distinct and in range -> yes
# missing value can be 0 or n -> ok, same code
# extra space -> O(1)
# sum formula instead? -> works, but n * (n + 1) / 2 can overflow int

# design:
# XOR of all idx and values
# xor of 0..n and all values


# nums holds n distinct values out of 0..n
# T: O(n), S: O(1)
def missing_number(nums):
    res = len(nums)
    for i in range(len(nums)):
        res ^= i ^ nums[i]
    return res


def test(label, nums, want):
    got = missing_number(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [3, 0, 1], 2)
    test("missing-zero", [2, 1], 0)
    test("missing-n", [0, 1], 2)


main()


# follow-up:
# 1. two missing values -> split the XOR at a differing bit
# 2. related problem -> bit-math-matrix/must/single-number.py
