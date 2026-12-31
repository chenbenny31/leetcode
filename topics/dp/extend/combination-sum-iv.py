# problem:
# LC 377 Combination Sum IV (Medium)
# count the ordered sequences of nums (each reusable) that sum to target

# clarify:
# order -> matters: 1+2 and 2+1 both count
# nums -> distinct and positive, assumed (given)
# target unreachable -> 0

# design:
# count sequences DP
# swap the loops: amounts outside, coins inside


# LC 377: 1 + 2 and 2 + 1 count twice
# T: O(amount * len(coins)), S: O(amount)
def count_sequences(coins, amount):
    # ways[a] = num of ordered coin sequences that make a
    ways = [0] * (amount + 1)
    ways[0] = 1
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                ways[a] += ways[a - coin]
    return ways[amount]


def test(label, coins, amount, want):
    got = count_sequences(coins, amount)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("order-matters", [1, 2], 3, 3)
    test("exact-one", [5], 5, 1)
    test("unreachable", [3], 2, 0)


main()


# follow-up:
# 1. unordered combinations -> loop over coins before sums
# 2. related problem -> dp/must/coin-change.py
