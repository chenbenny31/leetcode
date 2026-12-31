# problem:
# LC 1048 Longest String Chain (Medium)
# longest chain of words where each adds one letter to the previous word

# clarify:
# letter order -> kept: one letter inserted anywhere, no reordering
# dup words -> no step between them, same chain length
# empty list -> 0
# input order -> irrelevant, a copy is sorted by len

# design:
# DP over words by length
# sort by len; dp[word] = 1 + best dp with 1 char deleted


# T: O(n * (log n + L^2)), S: O(n * L)
def longest_str_chain(words):
    # dp[word] = longest chain ending at word
    dp = {}
    best = 0
    for word in sorted(words, key=len):
        cur = 1
        for i in range(len(word)):
            prev = word[:i] + word[i + 1:]
            if prev in dp:
                cur = max(cur, dp[prev] + 1)
        dp[word] = cur
        best = max(best, cur)
    return best


def test(label, words, want):
    got = longest_str_chain(words)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("branching", ['abcd', 'abd', 'a', 'abc', 'b', 'ab'], 4)
    test("length-gap", ['a', 'abc'], 1)
    test("two-chains", ['x', 'xy', 'q', 'qr', 'qrs'], 3)
    test("single", ['z'], 1)


main()


# follow-up:
# 1. reconstruct chain -> store the best shorter predecessor
# 2. related problem -> dp/must/longest-increasing-subsequence.py
