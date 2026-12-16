# 04 · Register Bit Ops (Cisco embedded, Easy) — masks on a 32-bit register
# (1) set / clear / toggle / test bit idx of a register
# (2) read the field of `width` bits starting at bit `pos`; write a value into it
# (3) power of two, count set bits, reverse the 32 bits, swap the 4 bytes
#
# clarify:
# bit 0 -> least significant bit
# idx and pos in 0..31, width in 1..32, pos + width <= 32 -> assume valid
# value wider than the field -> extra high bits are dropped
# core idea: 1 << idx is a number with only bit idx on; OR turns it on, AND NOT turns it
# off, XOR flips it.


# T: O(1) each, S: O(1).
def set_bit(reg, idx):
    return reg | (1 << idx)


def clear_bit(reg, idx):
    return reg & ~(1 << idx)


def toggle_bit(reg, idx):
    return reg ^ (1 << idx)


def test_bit(reg, idx):
    # move bit idx down to position 0, then look only at that bit
    bit = (reg >> idx) & 1
    return bit == 1


# Shift the field down to bit 0, keep its low `width` bits.
def get_field(reg, pos, width):
    # width ones, e.g. width 3 -> 0b111
    ones = (1 << width) - 1
    return (reg >> pos) & ones


# Clear the old field, cut the new value to width bits, then put it in place.
def set_field(reg, pos, width, value):
    ones = (1 << width) - 1
    cleared = reg & ~(ones << pos)
    return cleared | ((value & ones) << pos)


# A nonzero power of two has exactly one set bit.
def is_power_of_two(value):
    return value != 0 and (value & (value - 1)) == 0


# Look at the lowest bit, then shift it out. T: O(32).
def count_set_bits(value):
    count = 0
    while value != 0:
        count += value & 1
        value >>= 1
    return count


# Append bits from low to high, leading zeros included. T: O(32).
def reverse_bits(value):
    out = 0
    for _ in range(32):
        out = (out << 1) | (value & 1)
        value >>= 1
    return out


# Same idea as reverse_bits, but 8 bits at a time: take bytes from the low end.
def byte_swap32(value):
    out = 0
    for _ in range(4):
        out = (out << 8) | (value & 0xFF)
        value >>= 8
    return out


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("set-high", set_bit(0, 31), 0x80000000)
    test("clear", clear_bit(0b1010, 3), 0b0010)
    test("toggle", toggle_bit(0b1010, 0), 0b1011)
    test("test-bit", test_bit(0b1010, 3) and not test_bit(0b1010, 0), True)
    test("get-field", get_field(0xABCD, 4, 8), 0xBC)
    test("set-field-truncates", set_field(0xFFFF, 4, 4, 0x12), 0xFF2F)
    test("power-of-two", is_power_of_two(64) and not is_power_of_two(0), True)
    test("count-all-ones", count_set_bits(0xFFFFFFFF), 32)
    test("reverse-bits", reverse_bits(1), 0x80000000)
    test("byte-swap", byte_swap32(0x12345678), 0x78563412)


main()

# follow-up (C-only, say it out loud):
# 1. memory-mapped register -> volatile uint32_t *reg = (volatile uint32_t *)ADDR
# 2. why volatile -> every read / write really happens; it does NOT make it atomic
# 3. ISR also updates the register -> disable IRQs around read-modify-write, restore
# 4. write-one-to-clear status -> write just the mask; zeros leave other bits alone
# 5. in C use 1u << idx -> signed 1 << 31 is undefined; width 32 needs its own case
# 6. faster count -> value &= value - 1 drops the lowest 1 (1100 -> 1000), O(ones)
