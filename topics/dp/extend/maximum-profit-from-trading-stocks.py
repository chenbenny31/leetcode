# problem:
# LC 2291 Maximum Profit From Trading Stocks
# Pick each stock at most once to maximize profit under a budget

# clarify:
# budget -> spent on present prices

# design:
# knapsack: weight = price, value = gain


# T: O(n*budget), S: O(budget)
def maximum_profit(present, future, budget):
    # dp[b] = best profit with budget b
    dp = [0] * (budget + 1)
    for i in range(len(present)):
        gain = future[i] - present[i]
        if gain <= 0:
            continue
        for b in range(budget, present[i] - 1, -1):
            dp[b] = max(dp[b], dp[b - present[i]] + gain)
    return dp[budget]


def test(label, present, future, budget, want):
    ok = maximum_profit(present, future, budget) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("budget", [2, 3], [5, 7], 3, 4)
    test("expensive", [4], [7], 1, 0)
    test("loss", [3], [2], 5, 0)


main()


# follow-up:
# 1. unlimited shares -> update budgets in ascending order
# 2. related problem -> dp/must/partition-equal-subset-sum.py
