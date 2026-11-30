# T: O(n^3), n suff, n cut each, O(n) slice
def word_break_memo(s, word_dict): 
    words = set(word_dict)
    memo = {}

    def dfs(start):
        if start == len(s):
            return True
        if start in memo:
            return memo[start]
        for end in range(start + 1, len(s) + 1):
            if s[start : end] in words and dfs(end):
                memo[start] = True
                return True
        memo[start] = False
        return False

    return dfs(0)

# T: O(n * w * l), W = words of len <= l
def word_break(s, word_dict):
    n = len(s)
    dp = [False] * (n + 1) # dp[i] = True if s[:end] can be split
    dp[0] = True
    for end in range(1, n + 1):
        for word in word_dict:
            start = end - len(word)
            if start >= 0 and dp[start] and s[start:end] == word:
                dp[end] = True
                break
    return dp[n]
