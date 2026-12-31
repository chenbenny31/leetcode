# problem:
# LC 1143 Longest Common Subsequence (Medium)
# return len of the longest subsequence common to text1 and text2 (0 if none)

# clarify:
# subsequence, not substring -> gaps allowed
# case-sensitive -> compare chars as is
# empty str -> 0
# len only? -> yes; the str itself -> follow-up

# design:
# 2D DP over two prefixes
# last chars equal -> diagonal + 1; else best of dropping one char from a side


# T: O(m * n), S: O(m * n)
def longest_common_subsequence(text1, text2):
    # dp[i][j] = LCS len of text1[0, i) and text2[0, j)
    m = len(text1)
    n = len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def test(label, text1, text2, want):
    ok = longest_common_subsequence(text1, text2) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("skip-chars", "axbycz", "abc", 3)
    test("crossing", "abcd", "acbd", 3)
    test("disjoint", "abc", "def", 0)
    test("empty", "", "abc", 0)


main()


# ==================== follow-up 1 ====================
# O(min(m, n)) space -> two rows prev / cur over the shorter str


# T: O(m * n), S: O(min(m, n))
def lcs_two_rows(text1, text2):
    if len(text1) < len(text2):
        text1, text2 = text2, text1
    n = len(text2)
    prev = [0] * (n + 1)
    cur = [0] * (n + 1)
    for i in range(1, len(text1) + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                cur[j] = prev[j - 1] + 1
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev, cur = cur, prev
    return prev[n]


# ==================== follow-up 2 ====================
# return the LCS -> walk back from dp[m][n]: equal -> take, else go to the larger side


# T: O(m * n), S: O(m * n)
def lcs_string(text1, text2):
    # dp[i][j] = LCS len of text1[0, i) and text2[0, j)
    m = len(text1)
    n = len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    i = m
    j = n
    result = []
    while i > 0 and j > 0:
        if text1[i - 1] == text2[j - 1]:
            result.append(text1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    result.reverse()
    return "".join(result)


# ==================== follow-up 4 ====================
# standalone: dp/extend/shortest-common-supersequence.py
# shortest supersequence (LC 1092) -> same walk back, also emit the skipped chars


# T: O(m * n), S: O(m * n)
def shortest_common_supersequence(text1, text2):
    # dp[i][j] = LCS len of text1[0, i) and text2[0, j)
    m = len(text1)
    n = len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    i = m
    j = n
    result = []
    while i > 0 and j > 0:
        if text1[i - 1] == text2[j - 1]:
            result.append(text1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            result.append(text1[i - 1])
            i -= 1
        else:
            result.append(text2[j - 1])
            j -= 1
    # what is left of one str goes in front
    while i > 0:
        result.append(text1[i - 1])
        i -= 1
    while j > 0:
        result.append(text2[j - 1])
        j -= 1
    result.reverse()
    return "".join(result)


# ==================== follow-up 6 ====================
# standalone: dp/extend/longest-palindromic-subseq.py
# longest palindromic subsequence (LC 516) -> match the ends or skip one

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


# ==================== follow-up 7 ====================
# longest common substring -> a mismatch gives 0; answer = the max cell


# T: O(m * n), S: O(n)
def longest_common_substring(text1, text2):
    n = len(text2)
    # dp[j] = len of the common suffix of text1[0, i) and text2[0, j)
    dp = [0] * (n + 1)
    best = 0
    for i in range(1, len(text1) + 1):
        # downward, so dp[j - 1] is still the previous row
        for j in range(n, 0, -1):
            if text1[i - 1] == text2[j - 1]:
                dp[j] = dp[j - 1] + 1
                best = max(best, dp[j])
            else:
                dp[j] = 0
    return best

# follow-up:
# 3. a str of len <= max_len holding a and b -> exists iff |a| + |b| - LCS <= max_len
# 5. edit distance (LC 72), LC 115, LC 97 -> same 2D table, only the transition differs
