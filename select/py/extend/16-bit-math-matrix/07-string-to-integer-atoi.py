# LC 8 String to Integer (atoi) (Medium) — char scan, overflow check
# skip leading spaces, read an optional sign, then digits until a non-digit; clamp to
# [INT_MIN, INT_MAX]; return 0 if there are no digits
#
# clarify:
# whitespace -> spaces only
# junk after the digits -> ignored
# junk before the digits -> 0
# out of the 32-bit range -> clamp, not wrap

INT_MAX = 2**31 - 1
INT_MIN = -(2**31)


# core idea: one pass; check the overflow before result * 10 + digit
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
    # magnitude so far, always <= INT_MAX
    result = 0
    while i < n and s[i] >= "0" and s[i] <= "9":
        digit = ord(s[i]) - ord("0")
        # result * 10 + digit would exceed INT_MAX
        if result > (INT_MAX - digit) // 10:
            if sign == 1:
                return INT_MAX
            return INT_MIN
        result = result * 10 + digit
        i += 1
    return sign * result


# ==================== follow-up 2 ====================
# strict parse -> need a digit, no junk after, out of range is an error, not a clamp

# None = not a 32-bit int
def parse_int(s):
    n = len(s)
    i = 0
    sign = 1
    limit = INT_MAX
    if i < n and (s[i] == "+" or s[i] == "-"):
        if s[i] == "-":
            sign = -1
            limit = INT_MAX + 1
        i += 1
    if i == n:
        return None
    result = 0
    while i < n:
        if s[i] < "0" or s[i] > "9":
            return None
        digit = ord(s[i]) - ord("0")
        if result > (limit - digit) // 10:
            return None
        result = result * 10 + digit
        i += 1
    return sign * result


# ==================== tests ====================


def test(label, s, want):
    ok = my_atoi(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("spaces-sign-junk", "  -12ab", -12)
    test("no-digits", "a5", 0)
    test("overflow", "2147483648", INT_MAX)
    test("int-min", "-2147483648", INT_MIN)


main()

# follow-up:
# 1. why does INT_MIN work -> 2147483648 overflows the check, which returns INT_MIN
# 2. strict parse -> need a digit, no junk after, out of range is an error, not a clamp
