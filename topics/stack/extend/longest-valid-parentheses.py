# problem:
# LC 32 Longest Valid Parentheses (Hard)
# s has only '(' and ')'; return the len of the longest well-formed substring

# clarify:
# empty s -> return 0
# adjacent groups "()()" -> counted as one substring
# output -> the len only, not the substring

# design:
# stack of indices
# stack of idxs seeded with -1; len = i - top


# T: O(n), S: O(n)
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


def test(label, s, want):
    got = longest_valid(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", '(()', 2)
    test("lc-ex2", ')()())', 4)
    test("empty", '', 0)
    test("nested", '()(())', 6)


main()


# follow-up:
# 1. return substring -> save start and length at each maximum
# 2. O(1) extra space -> longestValidCounter: two counters, one pass in each direction
# 3. related problem -> stack/must/valid-parentheses.py
