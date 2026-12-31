# problem:
# LC 188 Best Time to Buy and Sell Stock IV (Hard)
# max profit with at most k transactions, holding at most one share at a time

# clarify:
# k = 0 -> 0
# empty prices -> no profit
# more k than useful -> the extra trades add nothing
# never profitable -> 0

# design:
# states per trade count
# hold[j] / free[j] per j <= k, O(n * k)


# T: O(n * k), S: O(k)
def max_profit_k(k, prices):
    # hold[j] / free[j] = best profit with j buys used, holding / not holding
    hold = [float("-inf")] * (k + 1)
    free = [0] * (k + 1)
    for price in prices:
        for j in range(1, k + 1):
            hold[j] = max(hold[j], free[j - 1] - price)
            free[j] = max(free[j], hold[j] + price)
    return free[k]


def test(label, k, prices, want):
    got = max_profit_k(k, prices)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-trade", 1, [1, 5, 2, 9], 8)
    test("two-trades", 2, [1, 5, 2, 9], 11)
    test("zero-k", 0, [1, 5, 2, 9], 0)
    test("falling", 2, [5, 3, 1], 0)


main()


# follow-up:
# 1. unlimited trades -> sum all positive daily differences
# 2. related problem -> dp/must/stock-cooldown.py
