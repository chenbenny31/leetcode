# problem:
# LC 65 Valid Number (Hard)
# is s a num: optional sign, digits with an optional '.', optional e/E + signed int?

# clarify:
# "4." and ".5" -> valid; "." alone -> not
# exponent -> needs a mantissa digit before e and an int (no dot) after it
# spaces, "inf", "nan" -> invalid
# empty str -> false

# design:
# Track digits, dot and exponent. Reset the digit flag after e or E.
# Accept a sign only at the start or immediately after the exponent marker.


# T: O(n), S: O(1)
def is_number(s):
    digit = False
    dot = False
    exponent = False
    for i, ch in enumerate(s):
        if "0" <= ch <= "9":
            digit = True
        elif ch in "+-":
            if i and s[i - 1] not in "eE":
                return False
        elif ch == "." and not dot and not exponent:
            dot = True
        elif ch in "eE" and digit and not exponent:
            exponent = True
            digit = False
        else:
            return False
    return digit


def test(label, s, want):
    got = is_number(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("signed-exp", '-1.5e+3', True)
    test("trailing-dot", '4.', True)
    test("lone-dot", '.', False)
    test("empty-exp", '1e', False)
    test("two-dots", "1.2.3", False)
    test("missing-base", "e2", False)
    test("signed-fraction", "-.3", True)
    test("internal-sign", "1-2", False)


main()


# follow-up:
# 1. surrounding spaces -> strip before scanning
# 2. underscores -> require adjacent digits on both sides
