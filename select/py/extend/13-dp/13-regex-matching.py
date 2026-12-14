# LC 10 Regular Expression Matching (Hard) — 2D DP over two prefixes
# does pattern p match all of s? '.' matches any one char; '*' matches zero or more of
# the element right before it
#
# clarify:
# whole str or substring -> the whole of s
# '*' at the start of p or "**" -> not given, p is valid
# empty s -> "a*" matches it
# chars -> lowercase letters besides '.' and '*'


# core idea: dp over prefixes; "x*" either matches nothing or eats one more char of s
# T: O(m * n), S: O(m * n)
def is_match(s, p):
    m = len(s)
    n = len(p)
    # dp[i][j] = the first i chars of s match the first j chars of p
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    # i starts at 0: "a*" can match the empty prefix
    for i in range(m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                # the x in "x*"
                starred = p[j - 2]
                # zero copies: drop "x*"
                zero = dp[i][j - 2]
                # one more copy: s[i - 1] matches x, and s before it still matches
                char_match = i > 0 and (starred == "." or starred == s[i - 1])
                more = char_match and dp[i - 1][j]
                dp[i][j] = zero or more
            else:
                pat_char = p[j - 1]
                char_match = i > 0 and (pat_char == "." or pat_char == s[i - 1])
                dp[i][j] = char_match and dp[i - 1][j - 1]
    return dp[m][n]


# ==================== follow-up 1 ====================
# wildcard (LC 44) -> '*': dp[i][j - 1] or dp[i - 1][j]; '?' like '.'

# '?' = any one char, '*' = any sequence. T: O(m * n), S: O(m * n)
def is_match_wildcard(s, p):
    m = len(s)
    n = len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for i in range(m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                # '*' eats nothing, or one more char of s
                dp[i][j] = dp[i][j - 1] or (i > 0 and dp[i - 1][j])
            elif i > 0 and (p[j - 1] == "?" or p[j - 1] == s[i - 1]):
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]


# ==================== follow-up 2 ====================
# O(n) space -> row i reads only rows i and i - 1: keep prev / cur

# T: O(m * n), S: O(n)
def is_match_rolling(s, p):
    m = len(s)
    n = len(p)
    # row i - 1
    prev = [False] * (n + 1)
    for i in range(m + 1):
        cur = [False] * (n + 1)
        cur[0] = i == 0
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                starred = p[j - 2]
                char_match = i > 0 and (starred == "." or starred == s[i - 1])
                cur[j] = cur[j - 2] or (char_match and prev[j])
            else:
                char_match = i > 0 and (p[j - 1] == "." or p[j - 1] == s[i - 1])
                cur[j] = char_match and prev[j - 1]
        prev = cur
    return prev[n]


# ==================== follow-up 3 ====================
# top-down -> dfs(i, j) on the two suffixes + memo; "x*" skips or eats one char

# T: O(m * n), S: O(m * n)
def is_match_memo(s, p):
    m = len(s)
    n = len(p)
    # memo[(i, j)] = does s from i match p from j
    memo = {}

    def dfs(i, j):
        if j == n:
            return i == m
        if (i, j) in memo:
            return memo[(i, j)]
        first = i < m and (p[j] == "." or p[j] == s[i])
        if j + 1 < n and p[j + 1] == "*":
            res = dfs(i, j + 2) or (first and dfs(i + 1, j))
        else:
            res = first and dfs(i + 1, j + 1)
        memo[(i, j)] = res
        return res

    return dfs(0, 0)


# ==================== tests ====================


def test(label, s, p, want):
    ok = is_match(s, p) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("star-zero", "b", "a*b", True)
    test("star-many", "aaab", "a*b", True)
    test("dot-star", "abc", "a.*", True)
    test("tail-mismatch", "ab", ".*c", False)


main()

# follow-up:
# 1. wildcard (LC 44) -> '*': dp[i][j - 1] or dp[i - 1][j]; '?' like '.'
# 2. O(n) space -> row i reads only rows i and i - 1: keep prev / cur
# 3. top-down -> dfs(i, j) on the two suffixes + memo; "x*" skips or eats one char
