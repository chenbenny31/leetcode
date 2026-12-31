# problem:
# LC 115 Distinct Subsequences
# Count ways to obtain t by deleting characters from s

# clarify:
# empty t -> one way

# design:
# update target prefix counts backwards to avoid reusing a character


# T: O(mn), S: O(n)
def num_distinct(s, t):
    dp = [0] * (len(t) + 1)
    dp[0] = 1
    for ch in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == ch:
                dp[j] += dp[j - 1]
    return dp[-1]


def test(label, s, t, want):
    ok = num_distinct(s, t) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("repeats", 'aaaa', 'aa', 6)
    test("empty-target", 'ab', '', 1)


main()


# follow-up:
# 1. large counts -> reduce modulo the requested base
# 2. related problem -> dp/must/longest-common-subsequence.py
