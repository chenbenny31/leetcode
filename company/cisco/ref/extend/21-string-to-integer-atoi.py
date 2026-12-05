# 21 · String to Integer (atoi) (extends must/01, Medium) — LC 8, char loop + clamp
# skip leading spaces, read one optional sign, then digits until the first non-digit.
# Clamp to [-2^31, 2^31 - 1]; return 0 when there are no digits
#
# clarify:
# leading spaces -> skipped; a space after the sign or between digits stops the read
# chars after the digits -> ignored
# no digits ("", "+", "abc") -> 0
# out of the 32-bit range -> clamp, both ends

INT_MAX = 2 ** 31 - 1
INT_MIN = -2 ** 31


# core idea: one pass with an idx: spaces, sign, digits; clamp at the end
# T: O(n), S: O(1)
def my_atoi(s):
    n = len(s)
    i = 0
    while i < n and s[i] == " ":
        i += 1

    sign = 1
    if i < n and (s[i] == "+" or s[i] == "-"):
        if s[i] == "-":
            sign = -1
        i += 1

    result = 0
    # "0" <= c <= "9", not isdigit(): isdigit is also true for chars like "²"
    while i < n and "0" <= s[i] <= "9":
        result = result * 10 + int(s[i])
        i += 1

    result = sign * result
    if result > INT_MAX:
        return INT_MAX
    if result < INT_MIN:
        return INT_MIN
    return result


def test(label, s, want):
    print(label, "PASS" if my_atoi(s) == want else "FAIL")


def main():
    test("empty", "", 0)
    test("plain", "42", 42)
    test("spaces-sign-junk", "  -12ab", -12)
    test("plus", "+7", 7)
    test("sign-only", "-", 0)
    test("two-signs", "+-1", 0)
    test("letter-first", "a5", 0)
    test("leading-zeros", "007", 7)
    test("space-inside", "1 2", 1)
    test("over-max", "2147483648", INT_MAX)
    test("exactly-min", "-2147483648", INT_MIN)
    test("under-min", "-2147483649", INT_MIN)


main()

# follow-up:
# 1. in C (int overflows) -> before result * 10 + d: if result > (INT_MAX - d) / 10, clamp
# 2. hex with 0x -> base 16, digit = c - "0" or c - "a" + 10
# 3. integer to str (itoa) -> % 10 and // 10 into a list, reverse; handle 0 and the sign
