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


# ==================== follow-up 1 ====================
# count the ways (LC 518) -> dp[a] += dp[a - coin], coins in the outer loop

# LC 518: num of combinations, order does not matter. Coins in the outer loop, so each
# combination is built in one coin order only: 1 + 2 and 2 + 1 count once
# T: O(amount * len(coins)), S: O(amount)
def change(amount, coins):
    # ways[a] = num of ways to make a with the coins handled so far
    ways = [0] * (amount + 1)
    ways[0] = 1
    for coin in coins:
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]


# ==================== follow-up 2 ====================
# which coins -> keep last[a] = the coin that set dp[a], walk back from amount

# the coins themselves, or None if amount can't be made
def coin_change_coins(coins, amount):
    dp = [INF] * (amount + 1)
    dp[0] = 0
    # last[a] = the coin that gave dp[a] its value
    last = [0] * (amount + 1)
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
                last[a] = coin
    if dp[amount] == INF:
        return None
    out = []
    a = amount
    while a > 0:
        out.append(last[a])
        a -= last[a]
    return out


# ==================== follow-up 4 ====================
# ordered sequences (LC 377) -> swap the loops: amounts outside, coins inside

# LC 377: 1 + 2 and 2 + 1 count twice. T: O(amount * len(coins)), S: O(amount)
def count_sequences(coins, amount):
    # ways[a] = num of ordered coin sequences that make a
    ways = [0] * (amount + 1)
    ways[0] = 1
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                ways[a] += ways[a - coin]
    return ways[amount]


# ==================== tests ====================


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
# 4. ordered sequences (LC 377) -> swap the loops: amounts outside, coins inside
# 5. why not greedy -> coins {1, 3, 4}, amount 6: greedy 4+1+1, best 3+3
