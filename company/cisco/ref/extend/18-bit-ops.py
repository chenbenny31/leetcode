# 18 · Flip / Clear a Bit, Count Set Bits (extends must/04, Easy) — x & (x - 1)
# (1) apply op "flip" or "clear" to bit idx (from the LSB) of a 32-bit value
# (2) count set bits without strings or builtins
#
# clarify:
# idx range -> 0..31; unknown op -> value unchanged
# core idea: 1 << idx has only bit idx on; x & (x - 1) removes the lowest 1 of x.


# T: O(1), S: O(1).
def apply_op(value, idx, op):
    mask = 1 << idx
    if op == "flip":
        return value ^ mask
    elif op == "clear":
        return value & ~mask
    return value


# One loop step per 1 bit. T: O(ones), S: O(1).
def count_bits(value):
    count = 0
    while value != 0:
        # 1100 - 1 = 1011; 1100 & 1011 = 1000: the lowest 1 is gone
        value &= value - 1
        count += 1
    return count


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("flip", apply_op(0b1010, 1, "flip"), 0b1000)
    test("clear", apply_op(0b1010, 3, "clear"), 0b0010)
    test("unknown-op", apply_op(0b1010, 3, "set?"), 0b1010)
    test("count", count_bits(0b10110000), 3)
    test("count-all-ones", count_bits(0xFFFFFFFF), 32)


main()

# follow-up:
# 1. set / test -> OR with the mask; (value >> idx) & 1
# 2. without the trick -> test each of the 32 bits, O(32)
