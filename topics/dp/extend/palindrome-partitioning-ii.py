# problem:
# LC 132 Palindrome Partitioning II
# Find the minimum cuts splitting a string into palindromes

# clarify:
# single palindrome -> zero cuts

# design:
# precompute palindrome intervals, then minimize cuts over valid final pieces


def palindrome_table(s):
    n = len(s)
    pal = [[False] * n for _ in range(n)]
    # i from the back, so pal[i + 1] is ready
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
    return pal


# T: O(n^2), S: O(n^2)
def min_cut(s):
    n = len(s)
    pal = palindrome_table(s)
    # dp[end] = min cuts for s[0, end]
    dp = [0] * n
    for end in range(n):
        if pal[0][end]:
            continue
        # cut before every char
        dp[end] = end
        for start in range(1, end + 1):
            if pal[start][end]:
                dp[end] = min(dp[end], dp[start - 1] + 1)
    return dp[n - 1]


def test(label, s, want):
    ok = min_cut(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", 'aab', 1)
    test("palindrome", 'aba', 0)


main()


# follow-up:
# 1. recover pieces -> save best previous cut
# 2. related problem -> backtracking/must/palindrome-partitioning.py
