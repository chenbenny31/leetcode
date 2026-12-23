# problem:
# LC 746 Min Cost Climbing Stairs (Easy)
# paying cost[i] lets you climb one or two steps from step i; start on step 0 or 1 and
# return the min cost to reach the top (index n)

# clarify:
# top -> index n, one past the last step
# start -> step 0 or 1 for free
# n < 2 -> 0 (LC: n >= 2)

# design:
# 1D DP, two variables
# dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])


# T: O(n), S: O(1)
def min_cost_climbing_stairs(cost):
    prev = 0
    cur = 0
    for i in range(2, len(cost) + 1):
        nxt = min(prev + cost[i - 2], cur + cost[i - 1])
        prev = cur
        cur = nxt
    return cur


def test(label, cost, want):
    got = min_cost_climbing_stairs(cost)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("skip-expensive", [1, 100, 1, 1, 1, 100], 3)
    test("alternate", [10, 1, 10, 1], 2)
    test("two-steps", [5, 2], 2)


main()


# follow-up:
# 1. reconstruct route -> store predecessor indices
# 2. k-step moves -> sliding minimum of paid costs
