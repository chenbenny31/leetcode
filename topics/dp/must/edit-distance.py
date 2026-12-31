# problem:
# LC 72 Edit Distance (Medium)
# return the min num of single-char inserts, deletes and replaces that turn word1 into
# word2

# clarify:
# costs -> 1 each
# empty word -> answer = len of the other
# case-sensitive -> compare chars as is
# only the num -> the ops themselves -> follow-up

# design:
# 2D DP over two prefixes
# equal last chars cost nothing; else 1 + best of replace / delete / insert


# T: O(m * n), S: O(m * n)
def min_distance(word1, word2):
    # dp[i][j] = edits to turn word1[0, i) into word2[0, j)
    m = len(word1)
    n = len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    # to empty: delete all i chars; from empty: insert all j chars
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # replace, delete word1[i - 1], insert word2[j - 1]
                dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def test(label, word1, word2, want):
    ok = min_distance(word1, word2) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("replace", "ab", "ac", 1)
    test("shift", "abc", "bcd", 2)
    test("classic", "kitten", "sitting", 3)
    test("empty", "", "ab", 2)


main()


# ==================== follow-up 1 ====================
# O(n) space -> row i reads only row i - 1: prev / cur rows, cur[0] = i, swap


# T: O(m * n), S: O(n)
def min_distance_two_rows(word1, word2):
    n = len(word2)
    prev = [0] * (n + 1)
    cur = [0] * (n + 1)
    for j in range(n + 1):
        prev[j] = j
    for i in range(1, len(word1) + 1):
        cur[0] = i
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev, cur = cur, prev
    return prev[n]


# ==================== follow-up 3 ====================
# return the ops -> walk back from dp[m][n] along the choice that gave each cell


# T: O(m * n), S: O(m * n); ops are listed from left to right
def edit_ops(word1, word2):
    # dp[i][j] = edits to turn word1[0, i) into word2[0, j)
    m = len(word1)
    n = len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    # to empty: delete all i chars; from empty: insert all j chars
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # replace, delete word1[i - 1], insert word2[j - 1]
                dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])

    i = m
    j = n
    ops = []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and word1[i - 1] == word2[j - 1]:
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
            ops.append(("replace", word1[i - 1], word2[j - 1]))
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            ops.append(("delete", word1[i - 1], ""))
            i -= 1
        else:
            ops.append(("insert", "", word2[j - 1]))
            j -= 1
    ops.reverse()
    return ops


# ==================== follow-up 4 ====================
# standalone: dp/extend/one-edit-distance.py
# exactly one edit apart? (LC 161) -> skip to the first mismatch, compare the rest


# T: O(n), S: O(n) for the substrs
def is_one_edit_distance(s, t):
    if len(s) > len(t):
        s, t = t, s
    if len(t) - len(s) > 1:
        return False
    for i in range(len(s)):
        if s[i] != t[i]:
            # same len: replace; else skip one char of the longer
            if len(s) == len(t):
                return s[i + 1:] == t[i + 1:]
            return s[i:] == t[i + 1:]
    # no mismatch: one edit only if t has one more char
    return len(t) == len(s) + 1


# follow-up:
# 2. only insert / delete allowed -> m + n - 2 * LCS(word1, word2)
