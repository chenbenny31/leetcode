# problem:
# LC 44 Wildcard Matching
# Match the whole string with ? for one char and * for any sequence

# clarify:
# star -> may consume zero chars

# design:
# '*': dp[i][j - 1] or dp[i - 1][j]; '?' like '.'


# '?' = any one char, '*' = any sequence
# T: O(mn), S: O(n)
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


def test(label, s, p, want):
    ok = is_match_wildcard(s, p) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wildcards", 'abc', 'a*?', True)
    test("empty", '', '?', False)


main()


# follow-up:
# 1. recover matches -> backtrack a full DP table
# 2. related problem -> dp/must/regex-matching.py
