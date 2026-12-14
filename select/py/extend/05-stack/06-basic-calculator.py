# LC 224 Basic Calculator (Hard) — running sum + stack of (outer sum, sign) per '('
# evaluate valid expression of non-negative ints, + - ( ) and spaces; no eval()
#
# clarify:
# input valid? -> yes
# unary minus -> possible, e.g. "-(2+3)"; reads as 0 - val
# multi-digit nums -> yes
# overflow -> assume result fits in int


# core idea: only + and -, so keep a running sum; at '(' save outer sum + sign before the
# paren; at ')' fold the inner sum back as one term
# T: O(n), S: O(n)
def calculate(s):
    # sum of finished terms at the cur depth
    result = 0
    num = 0
    # sign before num
    sign = 1
    # one (outer result, sign before '(') per open paren
    saved = []
    for c in s:
        if "0" <= c <= "9":
            num = num * 10 + int(c)

        elif c == "+" or c == "-":
            result += sign * num
            num = 0
            sign = 1
            if c == "-":
                sign = -1

        elif c == "(":
            saved.append((result, sign))
            result = 0
            sign = 1

        elif c == ")":
            result += sign * num
            num = 0
            outer, outer_sign = saved.pop()
            # the paren's value becomes one signed term of the outer sum
            result = outer + outer_sign * result

    return result + sign * num


# ==================== follow-up 2 ====================
# + - * / with parens (LC 772) -> recursion: the LC 227 loop until ')' or end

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


# ==================== follow-up 3 ====================
# variables with given values -> look the name up in a dict where a num is read

# names are runs of lowercase letters, all present in values. T: O(n), S: O(n)
def calculate_vars(s, values):
    result = 0
    num = 0
    sign = 1
    saved = []
    n = len(s)
    pos = 0
    while pos < n:
        c = s[pos]
        if "0" <= c <= "9":
            num = num * 10 + int(c)
        elif "a" <= c <= "z":
            name = ""
            while pos < n and "a" <= s[pos] <= "z":
                name += s[pos]
                pos += 1
            num = values[name]
            # pos is already past the name
            continue
        elif c == "+" or c == "-":
            result += sign * num
            num = 0
            sign = 1
            if c == "-":
                sign = -1
        elif c == "(":
            saved.append((result, sign))
            result = 0
            sign = 1
        elif c == ")":
            result += sign * num
            num = 0
            outer, outer_sign = saved.pop()
            result = outer + outer_sign * result
        pos += 1
    return result + sign * num


# ==================== tests ====================


def test(label, s, want):
    ok = calculate(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("spaces", " 7 - 3 + 1 ", 5)
    test("minus-paren", "5-(2-3)", 6)
    test("nested", "2-(3-(4+1))", 4)
    test("unary-minus", "-(2+3)", -5)


main()

# follow-up:
# 1. + - * / without parens (LC 227) -> 02-basic-calculator-ii: keep the last term apart
# 2. + - * / with parens (LC 772) -> recursion: the LC 227 loop until ')' or end
# 3. variables with given values -> look the name up in a dict where a num is read
