# problem:
# LC 97 Interleaving String
# Can c be formed by weaving a and b while preserving both orders

# clarify:
# lengths -> must add up

# design:
# extend each reachable pair of prefixes by a matching character


# T: O(mn), S: O(n)
def is_interleave(a, b, c):
    if len(a) + len(b) != len(c):
        return False
    dp = [False] * (len(b) + 1)
    dp[0] = True
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if i == j == 0:
                continue
            ch = c[i + j - 1]
            from_a = i > 0 and dp[j] and a[i - 1] == ch
            from_b = j > 0 and dp[j - 1] and b[j - 1] == ch
            dp[j] = from_a or from_b
    return dp[-1]


def test(label, a, b, c, want):
    ok = is_interleave(a, b, c) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("valid", 'ab', 'cd', 'acbd', True)
    test("order", 'ab', 'cd', 'badc', False)
    test("length", "a", "b", "a", False)


main()


# follow-up:
# 1. number of interleavings -> add predecessor counts
# 2. related problem -> dp/must/longest-common-subsequence.py
