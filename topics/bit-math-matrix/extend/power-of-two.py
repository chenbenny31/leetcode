# problem:
# LC 231 Power of Two
# Test whether an integer is a positive power of two

# clarify:
# zero -> false

# design:
# val > 0 and val & (val - 1) == 0; lowest bit: val & -val


# T: O(1), S: O(1)
def is_power_of_two(val):
    return val > 0 and val & (val - 1) == 0


def lowest_set_bit(val):
    return val & -val


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("power", is_power_of_two(8), True)
    test("zero", is_power_of_two(0), False)
    test("low-bit", lowest_set_bit(12), 4)


main()


# follow-up:
# 1. power of four -> require an even set-bit position
# 2. related problem -> bit-math-matrix/must/bit-ops.py
