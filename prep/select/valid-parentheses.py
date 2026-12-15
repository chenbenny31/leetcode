"""
s has only ()[]{}, valid if all has pair correctly

clarify:
    chars -> only brackets
    empty s -> also valid
"""

# push required close when meet open, close must match the top of stack, stack should clear at end
# T: O(n), S: O(n)
def is_valid(s):
    pair = {
        ")": "(",
        "]": "[",
        "}": "{"
    }
    stk = []
    for c in s:
        if c in pair:
            if not stk or stk[-1] != pair[c]:
                return False
            stk.pop()
        else:
            stk.append(c)
    return not stk

def test(label, s, want):
    ok = is_valid(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", "", True)
    test("pair", "()", True)
    test("all-kinds", "()[]{}", True)
    test("nested", "([])", True)
    test("wrong-type", "(]", False)
    test("crossed", "([)]", False)
    test("close-first", ")(", False)
    test("unclosed", "((", False)
    test("extra-close", "())", False)

main()

# min removals to make valid -> stack of open idx, drop unmatched
def min_remove_valid(s):
    chars = list(s)
    opens = []  # idx of "(" not matched yet
    for i in range(len(chars)):
        if chars[i] == "(":
            opens.append(i)
        elif chars[i] == ")":
            if opens:
                opens.pop()
            else:
                chars[i] = ""  # del extra ")"
    for i in opens:
        chars[i] = ""  # del extra "("
    return "".joins(chars)

# longest valid substr -> stack of idx, len = i - top
def longest_valid(s):
    stk = [-1]  # stk[0] = last idx no valid substr
    best = 0
    for i in range(len(s)):
        if s[i] == "(":
            stk.append(i)
            continue
        stk.pop()
        if stk:
            best = max(best, i - stk[-1])
        else:
            stk.append(i)
    return best
