# problem:
# LC 123 Best Time to Buy and Sell Stock III (Hard)
# max profit with at most two transactions, holding at most one share at a time

# clarify:
# empty prices -> no profit
# fewer than two trades -> allowed, it is "at most"
# never profitable -> 0

# design:
# 4-state DP
# best profit after buy1, sell1, buy2, sell2, each fed by the one before


# T: O(n), S: O(1)
def max_profit(prices):
    buy1 = -float("inf")
    buy2 = -float("inf")
    sell1 = 0
    sell2 = 0
    for price in prices:
        buy1 = max(buy1, -price)
        sell1 = max(sell1, buy1 + price)
        buy2 = max(buy2, sell1 - price)
        sell2 = max(sell2, buy2 + price)
    return sell2


def test(label, prices, want):
    got = max_profit(prices)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-trades", [3, 1, 4, 2, 6], 7)
    test("one-trade", [1, 2, 3, 4], 3)
    test("falling", [4, 3, 1], 0)
    test("single-day", [5], 0)


main()


# follow-up:
# 1. k trades -> keep buy and sell states per trade count
# 2. fee -> subtract it when selling
