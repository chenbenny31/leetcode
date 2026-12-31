# problem:
# LC 1049 Last Stone Weight II
# Minimize final stone weight by choosing pairs to smash

# clarify:
# equal stones -> both disappear

# design:
# max reachable s <= total / 2; total - 2 * s


# T: O(n*sum), S: O(sum)
def last_stone_weight_ii(stones):
    total = sum(stones)
    half = total // 2
    dp = [False] * (half + 1)
    dp[0] = True
    for stone in stones:
        for s in range(half, stone - 1, -1):
            if dp[s - stone]:
                dp[s] = True
    for s in range(half, -1, -1):
        if dp[s]:
            return total - 2 * s
    return total


def test(label, stones, want):
    ok = last_stone_weight_ii(stones) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("equal", [1, 1], 0)
    test("unequal", [2, 5], 3)
    test("multiple", [1, 2, 7], 4)


main()


# follow-up:
# 1. recover groups -> retain subset decisions
# 2. related problem -> dp/must/partition-equal-subset-sum.py
