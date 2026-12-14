# LC 39 Combination Sum (Medium) — backtracking with reuse (recurse on i, not i + 1)
# distinct positive candidates; return all unique combos summing to target, reuse ok
#
# clarify:
# candidates positive -> remain shrinks, recursion ends
# candidates distinct -> no dedup; dups -> follow-up (LC 40)
# reuse allowed -> recurse on i, not i + 1
# order inside a combo does not matter -> only pick pos >= start
# no combo -> return []


# core idea: sort; pick candidates in non-decreasing pos order; cut when one > remain
# T: O(n^(t / m)), S: O(t / m) + output — t = target, m = min candidate
def combination_sum(candidates, target):
    nums = sorted(candidates)
    n = len(nums)
    result = []
    # chosen values
    path = []

    # remain = target - sum(path); start = first pos allowed
    def dfs(start, remain):
        if remain == 0:
            result.append(path[:])
            return
        for i in range(start, n):
            # sorted: later candidates are too big too
            if nums[i] > remain:
                break
            path.append(nums[i])
            # i, not i + 1: same candidate may be reused
            dfs(i, remain - nums[i])
            path.pop()

    dfs(0, target)
    return result


# ==================== follow-up 1 ====================
# each used once, input has dups (LC 40) -> recurse on i + 1; skip dup if i > start


# T: O(n * 2^n), S: O(n) + output
def combination_sum2(candidates, target):
    nums = sorted(candidates)
    n = len(nums)
    result = []
    path = []

    def dfs(start, remain):
        if remain == 0:
            result.append(path[:])
            return
        for i in range(start, n):
            if nums[i] > remain:
                break
            # same value already tried at this depth
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1, remain - nums[i])
            path.pop()

    dfs(0, target)
    return result


# ==================== follow-up 2 ====================
# strs over {'1', '2'} with digit sum n -> dfs(remain): '1', then '2' if remain >= 2


# T: O(n * fib(n)), S: O(n) + output
def digit_sum_strings(n):
    result = []
    path = []

    def dfs(remain):
        if remain == 0:
            result.append("".join(path))
            return
        path.append("1")
        dfs(remain - 1)
        path.pop()
        if remain >= 2:
            path.append("2")
            dfs(remain - 2)
            path.pop()

    dfs(n)
    return result


# ==================== follow-up 3 ====================
# cnt combos only (LC 518) -> dp[total] += dp[total - coin], coins in the outer loop


# T: O(n * target), S: O(target); C++ partial cnts can pass int: unsigned or long long
def count_combos(coins, target):
    # dp[total] = num of combos summing to total
    dp = [0] * (target + 1)
    dp[0] = 1
    for coin in coins:
        for total in range(coin, target + 1):
            dp[total] += dp[total - coin]
    return dp[target]


# ==================== follow-up 4 ====================
# order counts (LC 377) -> swap the loops: totals outside, nums inside


# T: O(n * target), S: O(target)
def count_orderings(nums, target):
    dp = [0] * (target + 1)
    dp[0] = 1
    for total in range(1, target + 1):
        for num in nums:
            if num <= total:
                dp[total] += dp[total - num]
    return dp[target]


# ==================== tests ====================


def test(label, candidates, target, want):
    ok = combination_sum(candidates, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("reuse", [3, 2], 6, [[2, 2, 2], [3, 3]])
    test("ones-or-five", [5, 1], 5, [[1, 1, 1, 1, 1], [5]])
    test("none", [4], 3, [])


main()

# follow-up:
# 1. each used once, input has dups (LC 40) -> recurse on i + 1; skip dup if i > start
# 2. strs over {'1', '2'} with digit sum n -> dfs(remain): '1', then '2' if remain >= 2
# 3. cnt combos only (LC 518) -> dp[total] += dp[total - coin], coins in the outer loop
# 4. order counts (LC 377) -> swap the loops: totals outside, nums inside
