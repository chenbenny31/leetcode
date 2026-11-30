# 07 · Word Break II (Moveworks onsite 2026-09, Hard) — LC 140
# str s and a dict of words (reusable); return every split of s into dict words,
# sentences joined by single spaces, any order; [] if no split
#
# clarify:
# len of s -> up to 20 on LC; the output itself can be exponential
# dup dict words -> the set dedups
# output order -> any


# ==================== solution 1: backtracking (start here) ====================
# cut a dict word off the front, recurse on the rest; at the end of s, the words
# picked on the way form one sentence

# core idea: cut a dict word off the front and recurse; the path at the end is a sentence
# T: O(2^n * n) worst case (every cut works), S: O(n) besides the output
def word_break(s, word_dict):
    # dict words for O(1) lookup
    words = set(word_dict)
    out = []
    # words picked so far
    path = []

    # reaching the end of s = one full sentence
    def backtrack(start):
        if start == len(s):
            out.append(" ".join(path))
            return
        for end in range(start + 1, len(s) + 1):
            word = s[start:end]
            if word not in words:
                continue
            path.append(word)
            backtrack(end)
            path.pop()

    backtrack(0)
    return out


# ==================== solution 2: memo (when asked to speed it up) ====================
# same cuts, but dfs(start) returns all sentences of s[start:] and is cached, so a
# suffix reached by several prefixes is solved once

# T: O(n^2 + output size), S: O(n * output size) — memo; output can be exponential
def word_break_memo(s, word_dict):
    words = set(word_dict)
    # memo[start] = all sentences of s[start:]
    memo = {}

    # dfs(n) = [""]: one empty sentence, not "no sentence"
    def dfs(start):
        if start == len(s):
            return [""]
        if start in memo:
            return memo[start]
        result = []
        for end in range(start + 1, len(s) + 1):
            word = s[start:end]
            if word not in words:
                continue
            # every sentence of the rest gets this word in front
            for tail in dfs(end):
                if tail == "":
                    result.append(word)
                else:
                    result.append(word + " " + tail)
        memo[start] = result
        return result

    return dfs(0)


# ==================== tests ====================

def test(label, s, word_dict, want):
    by_backtrack = sorted(word_break(s, word_dict))
    by_memo = sorted(word_break_memo(s, word_dict))
    ok = by_backtrack == sorted(want) and by_memo == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-word", "a", ["a"], ["a"])
    test("no-split", "ab", ["a"], [])
    test("reuse", "aa", ["a"], ["a a"])
    test("two-ways", "ab", ["a", "b", "ab"], ["a b", "ab"])
    test("dead-end-prefix", "abc", ["a", "ab", "c"], ["ab c"])
    test("lc-style", "catsdog", ["cat", "cats", "s", "dog"], ["cats dog", "cat s dog"])


main()

# follow-up:
# 1. only yes / no (LC 139) -> must/06-word-break
# 2. count the sentences -> dp[i] += dp[j] for each dict word s[j:i]
# 3. many prefixes share a suffix -> solution 2, memo[start] = sentences of s[start:]
