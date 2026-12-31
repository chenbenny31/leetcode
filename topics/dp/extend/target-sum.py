# problem:
# LC 494 Target Sum (Medium)
# count the ways to put + or - before each number of nums so the expression equals
# target

# clarify:
# zeros -> +0 and -0 count as two ways
# |target| > total or wrong parity -> 0
# values -> non-negative (LC), needed for the subset-sum form

# design:
# subset-sum count
# cnt subsets summing to (total + target) / 2


# nums >= 0
# T: O(n * goal), S: O(goal)
def find_target_sum_ways(nums, target):
    total = sum(nums)
    if abs(target) > total or (total + target) % 2 != 0:
        return 0
    goal = (total + target) // 2
    # dp[s] = num of subsets summing to s
    dp = [0] * (goal + 1)
    dp[0] = 1
    for num in nums:
        for s in range(goal, num - 1, -1):
            dp[s] += dp[s - num]
    return dp[goal]


def test(label, nums, target, want):
    got = find_target_sum_ways(nums, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero-sum", [1, 1], 0, 2)
    test("zeros", [0, 1], 1, 2)
    test("too-big", [1, 2], 5, 0)
    test("odd-parity", [1, 2], 0, 0)


main()


# follow-up:
# 1. recover signs -> save a predecessor for each reachable target
# 2. related problem -> dp/must/partition-equal-subset-sum.py
