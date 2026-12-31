# problem:
# LC 190 Reverse Bits (Easy)
# reverse the bits of a 32-bit unsigned integer

# clarify:
# width -> all 32 bits, leading zeros included
# 0 -> 0
# signedness -> uint32_t in and out

# design:
# shift bit by bit
# 32 times: result <<= 1, add the low bit, val >>= 1


# T: O(32), S: O(1)
def reverse_bits(val):
    result = 0
    for _ in range(32):
        result <<= 1
        result |= val & 1
        val >>= 1
    return result


def test(label, val, want):
    got = reverse_bits(val)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("low-bit", 1, 2147483648)
    test("pattern", 6, 1610612736)
    test("all-ones", 4294967295, 4294967295)
    test("zero", 0, 0)


main()


# follow-up:
# 1. repeated queries -> precompute reversed bytes
# 2. called many times -> swap halves by masks: 16, 8, 4, 2, 1 bits
# 3. related problem -> bit-math-matrix/must/single-number.py
