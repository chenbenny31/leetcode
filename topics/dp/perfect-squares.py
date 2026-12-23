# problem:
# LC 279 Perfect Squares (Medium)
# return the fewest perfect squares (1, 4, 9, ...) that sum to n

# clarify:
# n range -> 1..1e4 (LC), n = 0 would give 0
# a square may be used more than once
# return value -> the count, not the squares

# design:
# unbounded knapsack
# dp[i] = 1 + min of dp[i - j*j] over every square that fits


# T: O(n * sqrt(n)), S: O(n)
def num_squares(n):
    dp = list(range(n + 1))
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            dp[i] = min(dp[i], 1 + dp[i - j * j])
            j += 1
    return dp[n]


def test(label, n, want):
    got = num_squares(n)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("sum-of-three", 12, 3)
    test("is-square", 16, 1)
    test("needs-four", 7, 4)
    test("one", 1, 1)


main()


# follow-up:
# 1. recover squares -> store the best last square per sum
# 2. perfect cubes -> enumerate cubes instead of squares
