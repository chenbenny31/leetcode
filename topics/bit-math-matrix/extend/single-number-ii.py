# problem:
# LC 137 Single Number II (Medium)
# the element appearing once among triples, in O(n) time and O(1) space

# clarify:
# others -> assumed to appear exactly three times
# negatives -> bits are read through unsigned and the result cast back
# width -> 32-bit ints

# design:
# bit counts mod 3
# per bit, cnt the set bits mod 3


INT_MAX = 2**31 - 1


# T: O(32n), S: O(1)
def single_number_thrice(nums):
    res = 0
    for bit in range(32):
        cnt = 0
        for num in nums:
            cnt += (num >> bit) & 1
        if cnt % 3:
            res |= 1 << bit
    # bit 31 set = negative in 32 bits
    if res > INT_MAX:
        res -= 2**32
    return res


def test(label, nums, want):
    got = single_number_thrice(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [5, 2, 5, 5], 2)
    test("negative", [-4, 6, 6, 6], -4)
    test("alone", [9], 9)
    test("negative-triples", [-1, -1, -1, 3], 3)


main()


# follow-up:
# 1. other repetition counts -> take each bit frequency modulo k
# 2. related problem -> bit-math-matrix/must/single-number.py
