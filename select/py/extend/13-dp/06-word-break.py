# LC 139 Word Break (Medium) — recursion + memo, or prefix DP over split points
# return if s splits into a sequence of words from word_dict; words reusable
#
# clarify:
# words reusable -> no used-tracking
# every char of s must be covered -> answer = dp[n]
# case-sensitive -> compare as is
# empty s -> True
# sizes of s / dict -> huge dict: hash set + max_len (follow-up)


# ==================== solution 1: recursion + memo (start here) ====================
# same shape as Word Break II: cut a dict word off the front, ask if the rest splits


# core idea: can s[start:] be split; memo caches the answer for each suffix
# T: O(n^3) — n suffixes, n cuts each, O(n) substr, S: O(n + dict)
def word_break_memo(s, word_dict):
    n = len(s)
    words = set(word_dict)
    # memo[start] = s[start:] can be split
    memo = {}

    def dfs(start):
        if start == n:
            return True
        if start in memo:
            return memo[start]
        for end in range(start + 1, n + 1):
            if s[start:end] in words and dfs(end):
                memo[start] = True
                return True
        memo[start] = False
        return False

    return dfs(0)


# ==================== solution 2: bottom-up DP ====================
# same idea filled left to right


# core idea: s[0, i) splits if a word ends at i and the prefix before that word splits
# T: O(n * W * L), S: O(n) — W words of len <= L
def word_break(s, word_dict):
    n = len(s)
    # dp[i] = s[0, i) can be split into dict words
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for word in word_dict:
            # word would occupy s[start, i)
            start = i - len(word)
            if start >= 0 and dp[start] and s[start:i] == word:
                dp[i] = True
                break
    return dp[n]


# ==================== follow-up 1 ====================
# all sentences (LC 140) -> backtracking; memo start -> the sentences of s[start:]


# T: O(2^n) sentences in the worst case
def word_break_sentences(s, word_dict):
    n = len(s)
    words = set(word_dict)
    memo = {}

    def dfs(start):
        if start in memo:
            return memo[start]
        result = []
        for end in range(start + 1, n + 1):
            word = s[start:end]
            if word not in words:
                continue
            if end == n:
                result.append(word)
            else:
                for rest in dfs(end):
                    result.append(word + " " + rest)
        memo[start] = result
        return result

    return dfs(0)


# ==================== follow-up 2 ====================
# huge dict -> hash set; try only s[j:i] for j in [i - max_len, i)


# T: O(n * L^2), S: O(n + dict)
def word_break_max_len(s, word_dict):
    n = len(s)
    words = set(word_dict)
    max_len = 0
    for word in words:
        max_len = max(max_len, len(word))
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[n]


# ==================== follow-up 3 ====================
# cnt the spellings (element symbols, Morse) -> dp[i] += dp[i - len] per match


# pass both sides in one case. T: O(n * W * L), S: O(n); C++ long long
def count_spellings(s, symbols):
    n = len(s)
    # dp[i] = num of ways to spell s[0, i)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        for symbol in symbols:
            start = i - len(symbol)
            if start >= 0 and s[start:i] == symbol:
                dp[i] += dp[start]
    return dp[n]


# ==================== follow-up 4 ====================
# decode ways (LC 91) -> dp[i] from one digit (not '0') and two digits (10..26)


# T: O(n), S: O(n)
def num_decodings(s):
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        if s[i - 1] != "0":
            dp[i] += dp[i - 1]
        if i >= 2 and 10 <= int(s[i - 2:i]) <= 26:
            dp[i] += dp[i - 2]
    return dp[n]


# ==================== tests ====================


def test(label, s, word_dict, want):
    ok = word_break(s, word_dict) == want and word_break_memo(s, word_dict) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-words", "applepen", ["apple", "pen"], True)
    test("greedy-trap", "abcd", ["a", "abc", "bcd"], True)
    test("reuse", "aaaaa", ["aa", "aaa"], True)
    test("no-split", "aaaa", ["aaa"], False)


main()

# follow-up:
# 1. all sentences (LC 140) -> backtracking; memo start -> the sentences of s[start:]
# 2. huge dict -> hash set; try only s[j:i] for j in [i - max_len, i)
# 3. cnt the spellings (element symbols, Morse) -> dp[i] += dp[i - len] per match
# 4. decode ways (LC 91) -> dp[i] from one digit (not '0') and two digits (10..26)
