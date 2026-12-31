# problem:
# LC 150 Evaluate Reverse Polish Notation (Medium)
# tokens are ints or + - * /; return the value of the expression, / truncates toward 0

# clarify:
# input valid? -> yes, no error handling
# negative numbers -> "-3" is a number, "-" alone is the operator
# division by 0 -> never happens

# design:
# operand stack; operator pops right, then left, pushes result


def divide(a, b):
    quotient = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        return -quotient
    return quotient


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


def test(label, tokens, want):
    got = eval_rpn(tokens)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("nested", ['2', '1', '+', '3', '*'], 9)
    test("operand-order", ['10', '4', '-'], 6)
    test("truncate-to-zero", ['7', '-2', '/'], -3)
    test("single", ['-5'], -5)
    test("divide", ["7", "2", "/"], 3)


main()


# follow-up:
# 1. infix tokens -> use an operator stack for precedence
# 2. related problem -> stack/must/basic-calculator-ii.py
