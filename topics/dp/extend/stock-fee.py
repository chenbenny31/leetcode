# problem:
# LC 714 Best Time to Buy and Sell Stock with Transaction Fee (Medium)
# max profit from any number of trades, one share at a time, paying fee per completed
# trade

# clarify:
# fee -> paid once per buy-sell pair, charged at the sell
# empty prices -> 0
# fee above every gain -> 0
# still holding at the end -> not counted

# design:
# DP
# two states: hold, free; subtract fee on the sell


# T: O(n), S: O(1)
def max_profit_fee(prices, fee):
    hold = float("-inf")
    free = 0
    for price in prices:
        new_hold = max(hold, free - price)
        free = max(free, hold + price - fee)
        hold = new_hold
    return free


def test(label, prices, fee, want):
    got = max_profit_fee(prices, fee)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-trades", [1, 4, 2, 6], 1, 5)
    test("fee-too-big", [1, 2], 5, 0)
    test("one-trade", [3, 9], 2, 4)
    test("empty", [], 1, 0)


main()


# follow-up:
# 1. cooldown -> add a post-sale state
# 2. related problem -> dp/must/stock-cooldown.py
