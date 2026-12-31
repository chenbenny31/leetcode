# problem:
# LC 371 Sum of Two Integers
# Add signed integers using bit operations

# clarify:
# width -> signed 32 bits

# design:
# xor = sum without carry, (a & b) << 1 = carry; repeat


INT_MAX = 2**31 - 1


MASK = 2**32 - 1


# T: O(32), S: O(1)
def get_sum(a, b):
    a &= MASK
    b &= MASK
    while b:
        carry = ((a & b) << 1) & MASK
        a ^= b
        b = carry
    if a > INT_MAX:
        return ~(a ^ MASK)
    return a


def test(label, a, b, want):
    ok = get_sum(a, b) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", -3, 2, -1)
    test("positive", 3, 4, 7)


main()


# follow-up:
# 1. subtract -> add the two's complement
# 2. related problem -> bit-math-matrix/must/single-number.py
