# problem:
# LC 516 Longest Palindromic Subsequence (Medium)
# return the length of the longest palindromic subsequence of s

# clarify:
# subsequence -> chars may be skipped, not a substring
# empty s -> 0
# one char -> 1

# design:
# interval DP
# match the ends or skip one


# T: O(n^2), S: O(n)
def longest_palindrome_subseq(s):
    n = len(s)
    # dp[j] = longest palindromic subsequence in s[i..j]
    dp = [0] * n
    for i in range(n - 1, -1, -1):
        dp[i] = 1
        diag = 0
        for j in range(i + 1, n):
            below = dp[j]
            if s[i] == s[j]:
                dp[j] = diag + 2
            else:
                dp[j] = max(dp[j - 1], below)
            diag = below
    if n == 0:
        return 0
    return dp[n - 1]


def test(label, s, want):
    got = longest_palindrome_subseq(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("skip-inside", 'agbdba', 5)
    test("distinct", 'abc', 1)
    test("pair", 'aa', 2)
    test("empty", '', 0)


main()


# follow-up:
# 1. return subsequence -> retain the full DP table and backtrack
# 2. related problem -> dp/must/longest-common-subsequence.py
