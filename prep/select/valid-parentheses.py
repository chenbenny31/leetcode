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

# one bracket type -> counter instead of stack
# min removals make valid -> stk of open, drop the unmatched
# min addtions -> unmatched closes + leftover opens
