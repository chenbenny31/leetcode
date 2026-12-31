# problem:
# LC 22 Generate Parentheses (Medium)
# return every well-formed string of n pairs of parentheses

# clarify:
# n >= 1 -> yes; n = 0 gives {""}
# output order -> any (this code: '(' tried first)
# output size -> Catalan(n), fine for n <= 8

# design:
# backtracking with open / close counts
# "(" while open < n, ")" while close < open


# LC 22: every valid str of n pairs
# T: O(n * Catalan(n)), S: O(n) + output
def generate_parentheses(n):
    out = []
    path = []

    def dfs(opened, closed):
        if len(path) == 2 * n:
            out.append("".join(path))
            return
        if opened < n:
            path.append("(")
            dfs(opened + 1, closed)
            path.pop()
        if closed < opened:
            path.append(")")
            dfs(opened, closed + 1)
            path.pop()

    dfs(0, 0)
    return out


def test(label, n, want):
    got = generate_parentheses(n)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", 1, ['()'])
    test("two", 2, ['(())', '()()'])
    test("three", 3, ['((()))', '(()())', '(())()', '()(())', '()()()'])


main()


# follow-up:
# 1. count only -> Catalan DP over the first matching pair
# 2. related problem -> backtracking/must/subsets.py
