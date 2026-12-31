# problem:
# LC 122 Best Time to Buy and Sell Stock II (Medium)
# max profit from any number of trades, holding at most one share at a time

# clarify:
# empty prices -> no profit
# sell and buy again on the same day -> allowed, costs nothing
# never profitable -> 0

# design:
# sum positive differences
# add every positive day-to-day rise


# T: O(n), S: O(1)
def max_profit_unlimited(prices):
    total = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            total += prices[i] - prices[i - 1]
    return total


def test(label, prices, want):
    got = max_profit_unlimited(prices)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-trades", [1, 5, 3, 6], 7)
    test("falling", [5, 4, 3], 0)
    test("single-day", [7], 0)


main()


# follow-up:
# 1. fee per sale -> track holding and free balances
# 2. related problem -> dp/must/best-time-stock.py
