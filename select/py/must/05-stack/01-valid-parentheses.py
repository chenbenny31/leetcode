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


# ==================== follow-up 4 ====================
# longest valid substring (LC 32) -> stack of idxs seeded with -1; len = i - top

# LC 32: s of ( ) only; T: O(n), S: O(n)
def longest_valid(s):
    # stack[0] = last idx no valid substring can cross; above it the open "("
    stack = [-1]
    best = 0
    for i in range(len(s)):
        if s[i] == "(":
            stack.append(i)
            continue
        stack.pop()
        if stack:
            best = max(best, i - stack[-1])
        else:
            # a ")" with nothing to close is the new barrier
            stack.append(i)
    return best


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
# 4. longest valid substring (LC 32) -> stack of idxs seeded with -1; len = i - top
# 5. remove adjacent equal pairs (LC 1047) -> str as a stack: pop if top == c
