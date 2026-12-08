# 14 · Basic Calculator II (Cloudflare phone screen, 2022) — LC 227
# evaluate a string of non-negative integers, + - * / and spaces; no parentheses.
# * and / bind tighter than + and -; division truncates toward zero
#
# clarify:
# division -> truncates toward zero: -7 / 2 = -3 (Python's // would give -4)
# multi-digit numbers, spaces anywhere -> yes
# input always valid, no division by zero -> yes
# parentheses, unary minus -> no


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
    for pos in range(len(s)):
        ch = s[pos]
        if ch.isdigit():
            num = num * 10 + int(ch)

        # a number ends at the next operator or at the end of the string
        if ch in "+-*/" or pos == len(s) - 1:
            if op == "+":
                total += term
                term = num
            elif op == "-":
                total += term
                term = -num
            elif op == "*":
                term = term * num
            else:
                # int(a / b) truncates toward zero; a // b would floor
                term = int(term / num)
            op = ch
            num = 0
    return total + term


# ==================== follow-up 1 ====================
# parentheses (LC 772) -> recurse at "(", return the inner value at ")"

# the same loop; "(" evaluates the inside with a nested call whose value acts as num
# T: O(n), S: O(depth)
def calculate_parens(s):
    # pos = next char to read, shared by every nested call
    pos = 0

    def evaluate():
        nonlocal pos
        total = 0
        term = 0
        num = 0
        op = "+"
        while pos < len(s):
            ch = s[pos]
            pos += 1
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "(":
                num = evaluate()

            # a number ends at the next operator, at ")" or at the end of the string
            if ch in "+-*/)" or pos == len(s):
                if op == "+":
                    total += term
                    term = num
                elif op == "-":
                    total += term
                    term = -num
                elif op == "*":
                    term = term * num
                else:
                    term = int(term / num)
                op = ch
                num = 0
                if ch == ")":
                    break
        return total + term

    return evaluate()


# ==================== tests ====================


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
