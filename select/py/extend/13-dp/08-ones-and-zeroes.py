# LC 474 Ones and Zeroes (Medium) — 0/1 knapsack with two capacities
# strs are binary strs; pick the largest subset with at most m '0's and n '1's in total.
# Return the subset size.
#
# clarify:
# each str -> used at most once
# m, n -> upper limits, not exact
# nothing fits -> 0
# sizes -> strs up to ~600, m and n up to ~100


# cnt of '0' and of '1' in a binary str
def count_bits(word):
    zeros = 0
    ones = 0
    for ch in word:
        if ch == "0":
            zeros += 1
        else:
            ones += 1
    return zeros, ones


# core idea: dp[i][j] = largest subset using at most i zeros and j ones; each str is an
# item of weight (zeros, ones) and value 1; loop capacities downward so it is used once
# T: O(L * m * n) for L strs, S: O(m * n)
def find_max_form(strs, m, n):
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for word in strs:
        zeros, ones = count_bits(word)
        # downward, like 1D 0/1 knapsack: dp[i - zeros][j - ones] is still "without word"
        for i in range(m, zeros - 1, -1):
            for j in range(n, ones - 1, -1):
                dp[i][j] = max(dp[i][j], dp[i - zeros][j - ones] + 1)
    return dp[m][n]


# ==================== follow-up 3 ====================
# return the picked strs -> keep taken[k][i][j] and walk back from the last str


# T: O(L * m * n), S: O(L * m * n)
def find_max_form_picked(strs, m, n):
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    taken = []
    for word in strs:
        zeros, ones = count_bits(word)
        # use[i][j] = this word improved dp[i][j]
        use = [[False] * (n + 1) for _ in range(m + 1)]
        for i in range(m, zeros - 1, -1):
            for j in range(n, ones - 1, -1):
                if dp[i - zeros][j - ones] + 1 > dp[i][j]:
                    dp[i][j] = dp[i - zeros][j - ones] + 1
                    use[i][j] = True
        taken.append(use)
    result = []
    i = m
    j = n
    for k in range(len(strs) - 1, -1, -1):
        if taken[k][i][j]:
            result.append(strs[k])
            zeros, ones = count_bits(strs[k])
            i -= zeros
            j -= ones
    result.reverse()
    return result


# ==================== tests ====================


def test(label, strs, m, n, want):
    ok = find_max_form(strs, m, n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("pick-small-ones", ["0", "1", "01", "0011"], 2, 2, 3)
    test("zero-budget", ["0", "1"], 0, 1, 1)
    test("nothing-fits", ["00", "11"], 1, 1, 0)


main()

# follow-up:
# 1. why loop downward -> upward would use the same str twice (unbounded knapsack)
# 2. 1D version of the same idea -> LC 416 partition equal subset sum (13-dp/07)
# 3. return the picked strs -> keep taken[k][i][j] and walk back from the last str
# 4. a str may be reused -> loop both capacities upward
