# 14 · Basic Calculator II (Cloudflare phone screen, 2022) — LC 227
# evaluate a string of non-negative integers, + - * / and spaces; no parentheses.
# * and / bind tighter than + and -; division truncates toward zero
#
# clarify:
# division -> truncates toward zero: -7 / 2 = -3 (Python's // would give -4)
# multi-digit numbers, spaces anywhere -> yes
# input always valid, no division by zero -> yes
# parentheses, unary minus -> no (follow-ups 1, 2)


# a / b truncated toward zero, for b > 0
def div(a, b):
    if a < 0:
        return -(-a // b)
    return a // b


# core idea: keep the current term apart from the total; + or - closes the term into
# the total and starts a new one, * or / folds the number into the term
# T: O(n), S: O(1)
def calculate(s):
    # total = sum of the closed terms; term = the term being built, with its sign
    total = 0
    term = 0
    num = 0
    # op = operator in front of num
    op = "+"
    for idx in range(len(s)):
        ch = s[idx]
        if ch.isdigit():
            num = num * 10 + int(ch)

        # a number ends at the next operator or at the end of the string
        if ch in "+-*/" or idx == len(s) - 1:
            if op == "+":
                total += term
                term = num
            elif op == "-":
                total += term
                term = -num
            elif op == "*":
                term = term * num
            else:
                term = div(term, num)
            op = ch
            num = 0
    return total + term


def test(label, s, want):
    print(label, "PASS" if calculate(s) == want else "FAIL")


def main():
    test("mul-before-add", "3+2*2", 7)
    test("mul-first", "2*3+4", 10)
    test("spaces-around", " 3+5 / 2 ", 5)
    test("multi-digit", "12+34*2", 80)
    test("div-truncates", "7/2", 3)
    test("negative-term-truncates-toward-zero", "1-7/2", -2)
    test("mul-div-left-to-right", "14/3*2", 8)
    test("minus-left-to-right", "10-2-3", 5)
    test("single-number", "42", 42)
    test("zero-terms", "0*5-0", 0)


main()

# follow-up:
# 1. parentheses (LC 224 / 772) -> recurse at "(", return at ")"; or a stack of states
# 2. unary minus -> a "-" with no number before it starts a term: treat as 0 - x
# 3. stack version -> push +num / -num, fold the top on * and /, sum at the end; S: O(n)
# 4. invalid input -> tokenize first, check numbers and operators alternate, raise
# 5. floats -> parse digits and one ".", use / instead of div
# 6. variables (x = 3) -> dict name -> value, look the name up where num is read
