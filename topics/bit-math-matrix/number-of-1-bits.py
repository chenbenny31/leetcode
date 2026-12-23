# problem:
# LC 191 Number of 1 Bits (Easy)
# count the set bits of a 32-bit unsigned integer

# clarify:
# 0 -> 0
# all ones -> 32
# signedness -> uint32_t, so the top bit is an ordinary bit

# design:
# clear the lowest set bit
# n & (n - 1) clears the lowest set bit, one loop per set bit


# T: O(num of set bits), S: O(1)
def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def test(label, n, want):
    got = hamming_weight(n)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", 11, 3)
    test("zero", 0, 0)
    test("top-bit", 2147483648, 1)
    test("all-ones", 4294967295, 32)


main()


# follow-up:
# 1. signed input -> mask to the requested width
# 2. all counts to n -> dp[i] = dp[i >> 1] + (i & 1)
