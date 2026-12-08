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


# ==================== follow-up 1 ====================
# parentheses (LC 224 / 772) -> recurse at "(", return at ")"; or a stack of states

# "(" starts a nested call that returns the group's value at ")"; the group's value
# then acts as the cur num. T: O(n), S: O(depth)
def calculate_parens(s):
    # idx = next char to read, shared by every nested call
    idx = 0

    def parse():
        nonlocal idx
        total = 0
        term = 0
        num = 0
        op = "+"
        while idx < len(s):
            ch = s[idx]
            idx += 1
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "(":
                num = parse()

            if ch in "+-*/)" or idx == len(s):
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
                if ch == ")":
                    break
        return total + term

    return parse()


# ==================== follow-up 2 ====================
# unary minus -> a "-" with no number before it starts a term: treat as 0 - x

# a / b truncated toward zero, any signs (a unary minus can make b negative)
def div_any(a, b):
    q = abs(a) // abs(b)
    if (a < 0 and b > 0) or (a > 0 and b < 0):
        return -q
    return q


# a "-" where a number is expected is a sign: "1*-2", "-3", "2- -3"
def calculate_unary(s):
    total = 0
    term = 0
    num = 0
    op = "+"
    # sign of the num being read
    sign = 1
    # True right after an operator or at the start: a "-" now is a sign
    expect_num = True
    for idx in range(len(s)):
        ch = s[idx]
        if ch.isdigit():
            num = num * 10 + int(ch)
            expect_num = False
        elif ch == "-" and expect_num:
            sign = -sign
            continue

        if ch in "+-*/" or idx == len(s) - 1:
            num = sign * num
            if op == "+":
                total += term
                term = num
            elif op == "-":
                total += term
                term = -num
            elif op == "*":
                term = term * num
            else:
                term = div_any(term, num)
            op = ch
            num = 0
            sign = 1
            expect_num = True
    return total + term


# ==================== follow-up 3 ====================
# stack version -> push +num / -num, fold the top on * and /, sum at the end; S: O(n)

# stack of signed terms: + and - push a new one, * and / fold into the top
# T: O(n), S: O(n)
def calculate_stack(s):
    stack = []
    num = 0
    op = "+"
    for idx in range(len(s)):
        ch = s[idx]
        if ch.isdigit():
            num = num * 10 + int(ch)
        if ch in "+-*/" or idx == len(s) - 1:
            if op == "+":
                stack.append(num)
            elif op == "-":
                stack.append(-num)
            elif op == "*":
                stack.append(stack.pop() * num)
            else:
                stack.append(div(stack.pop(), num))
            op = ch
            num = 0
    return sum(stack)


# ==================== follow-up 4 ====================
# invalid input -> tokenize first, check numbers and operators alternate, raise

# split into ints and operators; anything else, or a wrong order, raises ValueError
def tokenize(s):
    tokens = []
    idx = 0
    while idx < len(s):
        ch = s[idx]
        if ch == " ":
            idx += 1
        elif ch.isdigit():
            num = 0
            while idx < len(s) and s[idx].isdigit():
                num = num * 10 + int(s[idx])
                idx += 1
            tokens.append(num)
        elif ch in "+-*/":
            tokens.append(ch)
            idx += 1
        else:
            raise ValueError("bad char: " + ch)

    # valid = num op num op ... num: odd len, nums at even idxs
    if len(tokens) % 2 == 0:
        raise ValueError("must start and end with a number")
    for i in range(len(tokens)):
        if i % 2 == 0 and not isinstance(tokens[i], int):
            raise ValueError("operator where a number should be")
        if i % 2 == 1 and isinstance(tokens[i], int):
            raise ValueError("two numbers in a row")
    return tokens


def calculate_checked(s):
    tokens = tokenize(s)
    total = 0
    term = tokens[0]
    for i in range(1, len(tokens), 2):
        op = tokens[i]
        num = tokens[i + 1]
        if op == "+":
            total += term
            term = num
        elif op == "-":
            total += term
            term = -num
        elif op == "*":
            term = term * num
        else:
            if num == 0:
                raise ZeroDivisionError("division by zero")
            term = div(term, num)
    return total + term


# ==================== follow-up 5 ====================
# floats -> parse digits and one ".", use / instead of div

# collect the chars of each number and parse them once with float(); / is real division
def calculate_float(s):
    total = 0.0
    term = 0.0
    # text = digits and "." of the number being read
    text = ""
    op = "+"
    for idx in range(len(s)):
        ch = s[idx]
        if ch.isdigit() or ch == ".":
            text += ch
        if ch in "+-*/" or idx == len(s) - 1:
            num = float(text)
            if op == "+":
                total += term
                term = num
            elif op == "-":
                total += term
                term = -num
            elif op == "*":
                term = term * num
            else:
                term = term / num
            op = ch
            text = ""
    return total + term


# ==================== follow-up 6 ====================
# variables (x = 3) -> dict name -> value, look the name up where num is read

# names are letters only; env[name] = its value
def calculate_vars(s, env):
    total = 0
    term = 0
    num = 0
    # name = letters of the variable being read, "" while reading a number
    name = ""
    op = "+"
    for idx in range(len(s)):
        ch = s[idx]
        if ch.isalpha():
            name += ch
        elif ch.isdigit():
            num = num * 10 + int(ch)
        if ch in "+-*/" or idx == len(s) - 1:
            if name:
                num = env[name]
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
            name = ""
    return total + term


# lines like "x = 3", "y = x * 2", then "x + y": returns the value of the last line
# that is not an assignment
def run(lines):
    env = {}
    last = None
    for line in lines:
        if "=" in line:
            name, expr = line.split("=")
            env[name.strip()] = calculate_vars(expr, env)
        else:
            last = calculate_vars(line, env)
    return last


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

# follow-up:
# 1. parentheses (LC 224 / 772) -> recurse at "(", return at ")"; or a stack of states
# 2. unary minus -> a "-" with no number before it starts a term: treat as 0 - x
# 3. stack version -> push +num / -num, fold the top on * and /, sum at the end; S: O(n)
# 4. invalid input -> tokenize first, check numbers and operators alternate, raise
# 5. floats -> parse digits and one ".", use / instead of div
# 6. variables (x = 3) -> dict name -> value, look the name up where num is read
