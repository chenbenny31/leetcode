# problem:
# LC 518 Coin Change II (Medium)
# count the combinations of coins (each reusable) that sum to amount

# clarify:
# order -> ignored: 1+2 and 2+1 are one way
# amount 0 -> 1 (the empty pick)
# amount unreachable -> 0
# coins -> distinct and positive, assumed (given)

# design:
# count combinations DP
# dp[a] += dp[a - coin], coins in the outer loop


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


def test(label, amount, coins, want):
    got = change(amount, coins)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("order-ignored", 4, [1, 2], 3)
    test("impossible", 3, [2], 0)
    test("zero-amount", 0, [7], 1)


main()


# follow-up:
# 1. minimum number -> minimize prior count plus one
# 2. related problem -> dp/must/coin-change.py
