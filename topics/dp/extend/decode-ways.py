# problem:
# LC 91 Decode Ways (Medium)
# 'A' -> "1" ... 'Z' -> "26". Count the ways to decode a digit string s

# clarify:
# leading '0' -> 0 ways, and "06" is not "6"
# '0' not part of 10 or 20 -> 0 ways
# empty s -> not expected (LC: len >= 1)
# chars -> digits only

# design:
# Fibonacci-style DP
# dp[i] from one digit (not '0') and two digits (10..26)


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


def test(label, s, want):
    got = num_decodings(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ones", '111', 3)
    test("too-big", '27', 1)
    test("zero-pair", '100', 0)
    test("leading-zero", '06', 0)


main()


# follow-up:
# 1. wildcard digits -> weight single and pair transitions
# 2. related problem -> dp/must/word-break.py
