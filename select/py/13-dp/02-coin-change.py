# LC 322 Coin Change (Medium) — unbounded knapsack DP
# unlimited coins of each value in coins; return the fewest coins that make amount
# exactly, or -1
#
# clarify:
# amount 0 -> 0 coins
# coin values positive -> yes
# no way -> -1

INF = float("inf")


# core idea: dp[a] = fewest coins for amount a = 1 + min over coins of dp[a - coin]
# T: O(amount * len(coins)), S: O(amount)
def coin_change(coins, amount):
    # dp[a] = fewest coins that make a; INF = not possible
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
    if dp[amount] == INF:
        return -1
    return dp[amount]


def test(label, coins, amount, want):
    ok = coin_change(coins, amount) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero", [1], 0, 0)
    test("one-coin", [2], 2, 1)
    test("repeat", [1], 3, 3)
    test("impossible", [2], 3, -1)
    test("too-big", [5], 3, -1)
    test("greedy-trap", [1, 3, 4], 6, 2)


main()

# follow-up:
# 1. count the ways (LC 518) -> dp[a] += dp[a - coin], coins in the outer loop
# 2. which coins -> keep last[a] = the coin that set dp[a], walk back from amount
# 3. BFS view -> amounts are nodes, a coin is an edge; BFS layers = num of coins
