# LC 20 Valid Parentheses (Easy) — stack of open brackets
# s has only ()[]{}; valid if every close bracket matches the latest unmatched open one
# and nothing is left open
#
# clarify:
# chars -> only the six brackets
# empty s -> valid


# core idea: push opens; a close must match the top; at the end the stack is empty
# T: O(n), S: O(n)
def is_valid(s):
    # pair[close] = its open bracket
    pair = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in pair:
            if not stack or stack[-1] != pair[c]:
                return False
            stack.pop()
        else:
            stack.append(c)
    return not stack


# ==================== follow-up 2 ====================
# min removals to make it valid (LC 1249) -> stack of open idxs, drop the unmatched

# LC 1249: s has letters and ( ); remove the fewest parens so it is valid
# T: O(n), S: O(n)
def min_remove_to_make_valid(s):
    chars = list(s)
    # idxs of the "(" not matched yet
    opens = []
    for i in range(len(chars)):
        if chars[i] == "(":
            opens.append(i)
        elif chars[i] == ")":
            if opens:
                opens.pop()
            else:
                # a ")" with nothing to close
                chars[i] = ""
    # the "(" that were never closed
    for i in opens:
        chars[i] = ""
    return "".join(chars)


# ==================== tests ====================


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

# follow-up:
# 1. one bracket type -> a counter instead of a stack
# 2. min removals to make it valid (LC 1249) -> stack of open idxs, drop the unmatched
# 3. min additions (LC 921) -> unmatched closes + leftover opens
