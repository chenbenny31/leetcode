# LC 131 Palindrome Partitioning (Medium) — backtracking on palindromic prefixes
# return every way to split s into substrings that are all palindromes
#
# clarify:
# every char used -> yes, in order
# single char -> a palindrome, so there is always one split
# output order -> any
# len of s -> small (<= 16), the output itself is exponential


def is_palindrome(s, left, right):
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


# core idea: choose the next palindromic prefix of the rest
# T: O(n * 2^n), S: O(n) + output
def partition(s):
    n = len(s)
    result = []
    # pieces chosen for s[0, start)
    path = []

    def dfs(start):
        if start == n:
            result.append(path[:])
            return
        for end in range(start, n):
            # only a palindromic piece can lead to a valid split
            if not is_palindrome(s, start, end):
                continue
            path.append(s[start:end + 1])
            dfs(end + 1)
            path.pop()

    dfs(0)
    return result


# ==================== follow-up 1 ====================
# O(1) checks -> pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])


# T: O(n^2), S: O(n^2)
def palindrome_table(s):
    n = len(s)
    pal = [[False] * n for _ in range(n)]
    # i from the back, so pal[i + 1] is ready
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
    return pal


# ==================== follow-up 2 ====================
# min cuts only (LC 132) -> dp over the same pal table


# T: O(n^2), S: O(n^2); s non-empty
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


# ==================== tests ====================


def test(label, s, want):
    ok = partition(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", "aba", [["a", "b", "a"], ["aba"]])
    test("pairs", "aabb", [["a", "a", "b", "b"], ["a", "a", "bb"],
                           ["aa", "b", "b"], ["aa", "bb"]])
    test("no-long", "ab", [["a", "b"]])


main()

# follow-up:
# 1. O(1) checks -> pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])
# 2. min cuts only (LC 132) -> dp over the same pal table, O(n^2)
