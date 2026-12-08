"""
clarify:
    div -> truncate, -7 / 2 = -3
    always valid input
    no parentheses and unary minus
"""

# keep cur term from total: +or- close term into total; *or/ fold num into term
def calculate(s):
    total = 0
    term = 0
    num = 0
    op = "+"
    for i in range(len(s)):
        c = s[i]
        if c.isdigit():
            num = num * 10 + int(c)
        if c in "+-*/" or i == len(s) - 1:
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
            op = c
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

            
