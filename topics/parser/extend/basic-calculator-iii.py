# problem:
# LC 772 Basic Calculator III (Hard)
# evaluate an expression with + - * / and parentheses, division truncating toward zero,
# without eval()

# clarify:
# spaces -> skipped
# unary '-' -> works at the start of a group, not right after '*' or '/'
# invalid input / divide by zero -> assumed not to happen

# design:
# recursive descent over a term stack
# recursion: the LC 227 loop until ')' or end


# T: O(n), S: O(n)
def calculate_full(s):
    pos = 0

    def parse():
        nonlocal pos
        # signed terms of this paren level
        terms = []
        num = 0
        op = "+"
        while pos < len(s):
            c = s[pos]
            pos += 1
            if "0" <= c <= "9":
                num = num * 10 + int(c)
            elif c == "(":
                num = parse()
            elif c != " ":
                if c == ")":
                    break
                apply(terms, op, num)
                op = c
                num = 0
        apply(terms, op, num)

        total = 0
        for term in terms:
            total += term
        return total

    def apply(terms, op, num):
        if op == "+":
            terms.append(num)
        elif op == "-":
            terms.append(-num)
        elif op == "*":
            terms[-1] *= num
        else:
            # truncate toward 0 like C++; Python // floors
            quotient = abs(terms[-1]) // abs(num)
            if (terms[-1] < 0) != (num < 0):
                quotient = -quotient
            terms[-1] = quotient

    return parse()


def test(label, s, want):
    got = calculate_full(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("precedence", '2+3*4-6/2', 11)
    test("paren-factor", '2*(3+4)*5', 70)
    test("nested", '10-(2*(3+4)-6/(1+2))', -2)
    test("paren-end", '9/(4-1)', 3)


main()


# follow-up:
# 1. unary operators -> parse a sign before each operand
# 2. related problem -> stack/must/basic-calculator.py
