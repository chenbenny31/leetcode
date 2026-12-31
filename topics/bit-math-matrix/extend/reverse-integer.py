# problem:
# LC 7 Reverse Integer
# Reverse decimal digits and preserve sign

# clarify:
# overflow -> return 0 outside signed 32 bits

# design:
# pop digits with % 10; check the limit before * 10 + digit


INT_MAX = 2**31 - 1


# 0 when the result leaves 32 bits
# T: O(digits), S: O(1)
def reverse_integer(val):
    sign = 1
    limit = INT_MAX
    if val < 0:
        sign = -1
        limit = INT_MAX + 1
    # work on the magnitude: % and // of a negative differ from C++
    rest = abs(val)
    result = 0
    while rest:
        digit = rest % 10
        rest //= 10
        if result > (limit - digit) // 10:
            return 0
        result = result * 10 + digit
    return sign * result


def test(label, val, want):
    ok = reverse_integer(val) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("negative", -120, -21)
    test("overflow", 1534236469, 0)


main()


# follow-up:
# 1. other bases -> take remainders in the requested base
# 2. related problem -> bit-math-matrix/must/single-number.py
