# LC 309 Best Time to Buy and Sell Stock with Cooldown (Medium) — state DP
# prices[i] = price on day i; any num of trades, hold at most one share, no buy on the
# day right after a sell; return the max profit
#
# clarify:
# empty prices -> 0
# prices -> non-negative ints
# sell and buy on the same day -> not possible, the next day is the cooldown
# a share still held at the end -> counts as nothing


# core idea: three states per day (holding / just sold / free to buy), each computed from
# yesterday's three
# T: O(n), S: O(1)
def max_profit(prices):
    # best profit while holding a share; -inf = impossible yet (C++: INT_MIN)
    hold = float("-inf")
    # best profit having sold today (tomorrow is the cooldown)
    sold = 0
    # best profit with no share and free to buy today
    rest = 0
    for price in prices:
        new_hold = max(hold, rest - price)
        new_sold = hold + price
        new_rest = max(rest, sold)
        hold = new_hold
        sold = new_sold
        rest = new_rest
    return max(sold, rest)


# ==================== follow-up 1 ====================
# transaction fee (LC 714) -> two states: hold, free; subtract fee on the sell

# T: O(n), S: O(1)
def max_profit_fee(prices, fee):
    hold = float("-inf")
    free = 0
    for price in prices:
        new_hold = max(hold, free - price)
        free = max(free, hold + price - fee)
        hold = new_hold
    return free


# ==================== follow-up 2 ====================
# at most k transactions (LC 188) -> hold[j] / free[j] per j <= k, O(n * k)

# T: O(n * k), S: O(k)
def max_profit_k(prices, k):
    # hold[j] / free[j] = best profit with j buys used, holding / not holding
    hold = [float("-inf")] * (k + 1)
    free = [0] * (k + 1)
    for price in prices:
        for j in range(1, k + 1):
            hold[j] = max(hold[j], free[j - 1] - price)
            free[j] = max(free[j], hold[j] + price)
    return free[k]


# ==================== follow-up 3 ====================
# cooldown of d days -> buy from the best free profit of day i - d - 1

# T: O(n), S: O(n)
def max_profit_cooldown(prices, days):
    n = len(prices)
    if n == 0:
        return 0
    # best[i] = best profit with no share after day i
    best = [0] * n
    hold = float("-inf")
    for i in range(n):
        # a buy on day i may only follow sells up to day i - days - 1
        before = 0
        if i - days - 1 >= 0:
            before = best[i - days - 1]
        hold = max(hold, before - prices[i])
        if i > 0:
            best[i] = max(best[i - 1], hold + prices[i])
    return best[n - 1]


# ==================== tests ====================


def test(label, prices, want):
    ok = max_profit(prices) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cooldown-bites", [2, 5, 0, 3], 3)
    test("rise", [1, 2, 3], 2)
    test("fall", [3, 2, 1], 0)
    test("empty", [], 0)


main()

# follow-up:
# 1. transaction fee (LC 714) -> two states: hold, free; subtract fee on the sell
# 2. at most k transactions (LC 188) -> hold[j] / free[j] per j <= k, O(n * k)
# 3. cooldown of d days -> buy from the best free profit of day i - d - 1
