# T: O(2^n * n)
def word_break(s, word_dict):
    words = set(word_dict)
    out = []
    path = []

    def backtrack(start):
        if start == len9s):
            out.append(" ".join(path))
            return
        for end in range(start + 1, len(s) + 1):
            word = s[start : end]
            if word not in words:
                continue
            path.append(word)
            backtrack(end)
            path.pop()

    backtrack(0)
    return out

# T: O(n^2)
def word_break_memo(s, word_dict):
    words = set(word_dict)
    memo = {}

    def dfs(start):
        if start == len(s):
            return [""]  # one empty sentence
        if start in memo:
            return memo[start]

        result = []
        for end in range(start + 1, len(s) + 1):
            word = s[start : end]
            if word not in words:
                continue

            for tail in dfs(end):
                if tail == "":
                    result.append(word)
                else:
                    result.append(word + " " + tail)

        memo[start] = result
        return result

    return dfs(0)
