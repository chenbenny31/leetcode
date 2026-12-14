# LC 227 Basic Calculator II (Medium) — stack of signed terms
# evaluate valid string of non-negative ints, + - * / and spaces; / truncates toward 0
#
# clarify:
# input valid? -> yes, no error handling
# parentheses / unary sign -> none (follow-up, LC 224 / 772)
# division -> truncates toward 0 (C++ int /); Python // floors, so divide magnitudes
# overflow -> assume every intermediate fits in int
# empty / all-space string -> 0


# a / b truncated toward 0, as C++ int division does
def divide(a, b):
    quotient = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        return -quotient
    return quotient


# core idea: * and / only change the last term, so keep signed terms: + pushes num,
# - pushes -num, * and / update the back; answer = sum of terms
# T: O(n), S: O(n)
def calculate(s):
    # signed terms whose sum is the answer
    terms = []
    # num being read
    num = 0
    # operator before num
    op = "+"
    n = len(s)
    for i in range(n):
        c = s[i]
        digit = "0" <= c <= "9"
        if digit:
            num = num * 10 + int(c)
        # apply the pending op at each operator, and once more at the end
        if (not digit and c != " ") or i == n - 1:
            if op == "+":
                terms.append(num)
            elif op == "-":
                terms.append(-num)
            elif op == "*":
                terms[-1] *= num
            else:
                terms[-1] = divide(terms[-1], num)
            op = c
            num = 0

    result = 0
    for term in terms:
        result += term
    return result


# ==================== follow-up 1 ====================
# O(1) extra space -> keep result + last; + / - folds last into result

# T: O(n), S: O(1)
def calculate_o1(s):
    # sum of the finished terms
    result = 0
    # the term * and / still act on
    last = 0
    num = 0
    op = "+"
    n = len(s)
    for i in range(n):
        c = s[i]
        digit = "0" <= c <= "9"
        if digit:
            num = num * 10 + int(c)
        if (not digit and c != " ") or i == n - 1:
            if op == "+":
                result += last
                last = num
            elif op == "-":
                result += last
                last = -num
            elif op == "*":
                last *= num
            else:
                last = divide(last, num)
            op = c
            num = 0
    return result + last


# ==================== follow-up 3 ====================
# simplify "a-(b-(c+a))" to "2a-b+c" -> stack of signs per open paren; coef per letter

# single lowercase letters, + - ( ); letters in a..z order, "0" if all cancel
# T: O(n), S: O(n)
def simplify(s):
    # coef[c] = net coefficient of letter 'a' + c
    coef = [0] * 26
    # signs[-1] = sign the innermost open paren applies to its content
    signs = [1]
    sign = 1
    for c in s:
        if c == "+":
            sign = 1
        elif c == "-":
            sign = -1
        elif c == "(":
            signs.append(signs[-1] * sign)
            sign = 1
        elif c == ")":
            signs.pop()
        elif c != " ":
            coef[ord(c) - ord("a")] += signs[-1] * sign

    out = ""
    for letter in range(26):
        val = coef[letter]
        if val == 0:
            continue
        if val < 0:
            out += "-"
        elif out:
            out += "+"
        if abs(val) != 1:
            out += str(abs(val))
        out += chr(ord("a") + letter)
    if not out:
        return "0"
    return out


# ==================== follow-up 4 ====================
# evaluate RPN (LC 150) -> operand stack; operator pops right, then left, pushes result

# T: O(n), S: O(n)
def eval_rpn(tokens):
    stack = []
    for token in tokens:
        if token == "+" or token == "-" or token == "*" or token == "/":
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                stack.append(divide(left, right))
        else:
            # may be negative, e.g. "-11"
            stack.append(int(token))
    return stack[-1]


# ==================== follow-up 5 ====================
# more precedence levels (^) -> shunting-yard: num stack + op stack

PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}


# pops one op and its two operands, pushes the result
def apply_top(nums, ops):
    op = ops.pop()
    right = nums.pop()
    left = nums.pop()
    if op == "+":
        nums.append(left + right)
    elif op == "-":
        nums.append(left - right)
    elif op == "*":
        nums.append(left * right)
    elif op == "/":
        nums.append(divide(left, right))
    else:
        # exponent assumed non-negative
        nums.append(left ** right)


# non-empty expression; ^ is right associative. T: O(n), S: O(n)
def calculate_power(s):
    nums = []
    ops = []
    num = 0
    n = len(s)
    for i in range(n):
        c = s[i]
        if "0" <= c <= "9":
            num = num * 10 + int(c)
            # the num ends here
            if i == n - 1 or not "0" <= s[i + 1] <= "9":
                nums.append(num)
                num = 0
        elif c != " ":
            # first run every stacked op that binds at least as tightly
            while ops and (PRECEDENCE[ops[-1]] > PRECEDENCE[c]
                           or (PRECEDENCE[ops[-1]] == PRECEDENCE[c] and c != "^")):
                apply_top(nums, ops)
            ops.append(c)
    while ops:
        apply_top(nums, ops)
    return nums[-1]


# ==================== tests ====================


def test(label, s, want):
    ok = calculate(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("precedence", "2+3*4", 14)
    test("spaces", " 6 / 3 * 2 ", 4)
    test("minus-divide", "1-7/2", -2)
    test("multi-digit", "12-10/3+40", 49)


main()

# follow-up:
# 1. O(1) extra space -> keep result + last; + / - folds last into result
# 2. parens and unary signs (LC 224 / 772) -> 06-basic-calculator
# 3. simplify "a-(b-(c+a))" to "2a-b+c" -> stack of signs per open paren; coef per letter
# 4. evaluate RPN (LC 150) -> operand stack; operator pops right, then left, pushes result
# 5. more precedence levels (^) -> shunting-yard: num stack + op stack
# 6. add(1, mul(2, 3)) calls -> company/archive/google/plan/029-nested-function-eval
# 7. RPN to infix -> company/archive/google/plan/068-rpn-to-infix
# 8. trailing operator, division by 0 -> settle the rule first, reject at the parse step
