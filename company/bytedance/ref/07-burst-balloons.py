# 07 · Burst Balloons (LC 312, Hard) — interval DP
# TikTok Infra round 2 (1point3acres 1194630, 2026-10)
# Adapted from select/py/extend/13-dp/14-burst-balloons.py
# bursting balloon i earns left * nums[i] * right with its current neighbors (missing
# neighbor = 1), then those two become adjacent; return the max total for bursting all
#
# clarify:
# values -> non-negative ints
# empty nums -> 0
# missing neighbor -> counts as 1, it is never burst
# overflow -> LC limits (n <= 300, values <= 100) fit in a C++ int


# T: O(n^3), S: O(n^2)
# core idea: choose the last balloon so its two neighbors are fixed.
def max_coins(nums):
    # nums padded with a 1 on both ends
    vals = [1]
    for num in nums:
        vals.append(num)
    vals.append(1)
    n = len(vals)

    # dp[left][right] = max coins from bursting every balloon strictly between them
    dp = [[0] * n for _ in range(n)]
    # shorter intervals first, so dp[left][last] and dp[last][right] are ready
    for gap in range(2, n):
        for left in range(n - gap):
            right = left + gap
            for last in range(left + 1, right):
                gain = vals[left] * vals[last] * vals[right]
                coins = dp[left][last] + gain + dp[last][right]
                dp[left][right] = max(dp[left][right], coins)
    return dp[0][n - 1]


# ==================== tests ====================


def test(label, nums, want):
    ok = max_coins(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 0)
    test("one", [5], 5)
    test("two", [2, 3], 9)
    test("three", [2, 3, 4], 36)
    test("zero-inside", [4, 0, 2], 12)


main()


# ==================== follow-up 2 ====================
# min cost to cut a stick (LC 1547)

# T: O(c^3), S: O(c^2)  # c cuts, each costs the current piece length
# core idea: try each first cut and solve the two resulting pieces.
def min_cost_cuts(n, cuts):
    # both stick ends and the cuts between them, in order
    points = [0]
    for cut in sorted(cuts):
        points.append(cut)
    points.append(n)
    size = len(points)
    # dp[left][right] = min cost to make every cut strictly between them
    dp = [[0] * size for _ in range(size)]
    for gap in range(2, size):
        for left in range(size - gap):
            right = left + gap
            length = points[right] - points[left]
            best = float("inf")
            for first in range(left + 1, right):
                best = min(best, dp[left][first] + dp[first][right])
            dp[left][right] = best + length
    return dp[0][size - 1]


# ==================== follow-up 4 ====================
# return the burst order

# T: O(n^3), S: O(n^2)
# core idea: emit both subintervals before their chosen last balloon.
def burst_order(nums):
    vals = [1]
    for num in nums:
        vals.append(num)
    vals.append(1)
    n = len(vals)
    dp = [[0] * n for _ in range(n)]
    # last_burst[left][right] = the balloon burst last inside (left, right)
    last_burst = [[-1] * n for _ in range(n)]
    for gap in range(2, n):
        for left in range(n - gap):
            right = left + gap
            for last in range(left + 1, right):
                gain = vals[left] * vals[last] * vals[right]
                coins = dp[left][last] + gain + dp[last][right]
                if last_burst[left][right] == -1 or coins > dp[left][right]:
                    dp[left][right] = coins
                    last_burst[left][right] = last

    order = []

    # Burst both halves before their shared boundary.
    def emit(left, right):
        if right - left < 2:
            return
        last = last_burst[left][right]
        emit(left, last)
        emit(last, right)
        # vals is shifted by one against nums
        order.append(last - 1)

    emit(0, n - 1)
    return order


# follow-up:
# 1. why "last", not "first" -> a first burst joins the neighbors, the halves interact
# 3. matrix chain multiplication -> same shape, split cost = dims[l] * dims[k] * dims[r]
