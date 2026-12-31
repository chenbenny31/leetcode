# problem:
# LC 1092 Shortest Common Supersequence
# Return a shortest string containing both inputs as subsequences

# clarify:
# tie -> any shortest answer

# design:
# walk the LCS table backward, emitting unmatched characters from either input


# T: O(mn), S: O(mn)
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


def test(label, text1, text2, want):
    ok = shortest_common_supersequence(text1, text2) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlap", 'ab', 'bc', 'abc')
    test("equal", 'a', 'a', 'a')
    test("reversed", "bc", "ab", "abc")


main()


# follow-up:
# 1. length only -> subtract LCS length from combined length
# 2. related problem -> dp/must/longest-common-subsequence.py
