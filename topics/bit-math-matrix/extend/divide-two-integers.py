# problem:
# LC 29 Divide Two Integers (Medium)
# 32-bit division without *, / or %

# clarify:
# rounding -> truncate toward zero
# INT_MIN / -1 -> INT_MAX
# divisor 0 -> assumed never
# INT_MIN as an operand -> magnitudes are taken in long long

# design:
# shift and subtract
# from the top bit down, subtract b << i whenever it still fits


# T: O(32), S: O(1)
def divide(dividend, divisor):
    a = abs(dividend)
    b = abs(divisor)
    res = 0
    for shift in range(31, -1, -1):
        if b << shift <= a:
            a -= b << shift
            res += 1 << shift
    if (dividend < 0) != (divisor < 0):
        return -res
    return min(res, (1 << 31) - 1)


def test(label, dividend, divisor, want):
    got = divide(dividend, divisor)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("negative-truncates", 7, -2, -3)
    test("overflow", -2147483648, -1, 2147483647)
    test("int-min", -2147483648, 1, -2147483648)
    test("zero", 0, 5, 0)


main()


# follow-up:
# 1. remainder -> restore the dividend sign on the unused portion
# 2. 64-bit inputs -> scan 64 shifts and adjust clamp bounds
