# LC 416 Partition Equal Subset Sum (Medium) — 0/1 knapsack, subset sum
# return if positive nums split into two subsets with equal sums
#
# clarify:
# values positive -> sums only grow, dp slot >= 0
# every element goes to one of the two subsets -> find a subset = total / 2
# total small -> O(total) table fits
# single element -> False


# core idea: odd total fails; else can some subset reach total / 2? 1D bool DP over sums
# T: O(n * sum), S: O(sum)
def can_partition(nums):
    total = sum(nums)
    if total % 2 != 0:
        return False
    half = total // 2
    # dp[s] = some subset of the items seen so far adds up to s
    dp = [False] * (half + 1)
    dp[0] = True
    for num in nums:
        # high to low: dp[s - num] is still from before num, so num is used once
        for s in range(half, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
    return dp[half]


# ==================== follow-up 2 ====================
# target sum with +/- signs (LC 494) -> cnt subsets summing to (total + target) / 2


# nums >= 0. T: O(n * goal), S: O(goal)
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


# ==================== follow-up 3 ====================
# coin change II (LC 518) -> unbounded: coins outside, sum upward


# T: O(n * amount), S: O(amount)
def change(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for s in range(coin, amount + 1):
            dp[s] += dp[s - coin]
    return dp[amount]


# ==================== follow-up 4 ====================
# last stone weight II (LC 1049) -> max reachable s <= total / 2; total - 2 * s


# T: O(n * sum), S: O(sum)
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


# ==================== follow-up 5 ====================
# max profit with a budget (LC 2291) -> knapsack: weight = price, value = gain


# T: O(n * budget), S: O(budget)
def maximum_profit(present, future, budget):
    # dp[b] = best profit with budget b
    dp = [0] * (budget + 1)
    for i in range(len(present)):
        gain = future[i] - present[i]
        if gain <= 0:
            continue
        for b in range(budget, present[i] - 1, -1):
            dp[b] = max(dp[b], dp[b - present[i]] + gain)
    return dp[budget]


# ==================== follow-up 6 ====================
# return the subset -> first[s] = pos of the num that first reached s; walk back


# nums positive; [] if there is no equal split. T: O(n * sum), S: O(sum)
def find_half_subset(nums):
    total = sum(nums)
    if total % 2 != 0:
        return []
    half = total // 2
    # first[s] = -1 while s is not reachable
    first = [-1] * (half + 1)
    for i in range(len(nums)):
        for s in range(half, nums[i] - 1, -1):
            rest = s - nums[i]
            if first[s] == -1 and (rest == 0 or first[rest] != -1):
                first[s] = i
    if half == 0 or first[half] == -1:
        return []
    result = []
    s = half
    while s > 0:
        result.append(nums[first[s]])
        s -= nums[first[s]]
    return result


# ==================== tests ====================


def test(label, nums, want):
    ok = can_partition(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", [3, 1, 1, 3], True)
    test("odd-total", [1, 2, 4], False)
    test("unreachable", [1, 1, 6], False)
    test("single", [2], False)


main()

# follow-up:
# 1. why loop the sum downward -> upward reuses num in one pass = unbounded knapsack
# 2. target sum with +/- signs (LC 494) -> cnt subsets summing to (total + target) / 2
# 3. coin change II (LC 518) -> unbounded: coins outside, sum upward; cnts combos
# 4. last stone weight II (LC 1049) -> max reachable s <= total / 2; total - 2 * s
# 5. max profit with a budget (LC 2291) -> knapsack: weight = price, value = gain
# 6. return the subset -> first[s] = pos of the num that first reached s; walk back
