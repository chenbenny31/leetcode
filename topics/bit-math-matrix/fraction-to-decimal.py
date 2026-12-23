# problem:
# LC 166 Fraction to Recurring Decimal (Medium)
# numerator / denominator as a str, with the repeating part in parentheses

# clarify:
# denominator 0 -> assumed never
# numerator 0 -> "0", never "-0"
# INT_MIN -> magnitudes are taken in long long
# terminating result -> no parentheses

# design:
# long division; the digits repeat once a remainder shows up again


# T: O(d), S: O(d) — d = |denominator| bounds the output len
def fraction_to_decimal(numerator, denominator):
    a = abs(numerator)
    b = abs(denominator)
    sign = ""
    if numerator * denominator < 0:
        sign = "-"
    parts = [sign, str(a // b)]
    rem = a % b
    if rem:
        parts.append(".")
    seen = {}
    while rem:
        if rem in seen:
            parts.insert(seen[rem], "(")
            parts.append(")")
            break
        seen[rem] = len(parts)
        rem *= 10
        parts.append(str(rem // b))
        rem %= b
    return "".join(parts)


def test(label, numerator, denominator, want):
    got = fraction_to_decimal(numerator, denominator)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("terminating-negative", -50, 8, '-6.25')
    test("repeat-after-prefix", 1, 6, '0.1(6)')
    test("repeat-from-start", 4, 333, '0.(012)')
    test("int-min", -2147483648, -1, '2147483648')


main()


# follow-up:
# 1. base b -> scale each remainder by b
# 2. limited precision -> stop at the cap and inspect the next digit
