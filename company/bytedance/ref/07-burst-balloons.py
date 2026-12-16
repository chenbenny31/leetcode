# copy of select/py/extend/13-dp/14-burst-balloons.py · reported: TikTok Infra round 2
# (1point3acres 1194630, 2026-10)
# LC 312 Burst Balloons (Hard) — interval DP on the last element
# bursting balloon i earns left * nums[i] * right with its current neighbors (missing
# neighbor = 1), then those two become adjacent; return the max total for bursting all
#
# clarify:
# values -> non-negative ints
# empty nums -> 0
# missing neighbor -> counts as 1, it is never burst
# overflow -> LC limits (n <= 300, values <= 100) fit in a C++ int


# core idea: pick the LAST balloon burst inside (left, right): its neighbors are then
# exactly left and right
# T: O(n^3), S: O(n^2)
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
                burst_last = vals[left] * vals[last] * vals[right]
                coins = dp[left][last] + burst_last + dp[last][right]
                dp[left][right] = max(dp[left][right], coins)
    return dp[0][n - 1]


# ==================== follow-up 2 ====================
# min cost to cut a stick (LC 1547) -> same DP over sorted cut points, pick first cut

# a cut costs the len of the piece being cut. T: O(c^3), S: O(c^2), c = num of cuts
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
            best = float("inf")
            for first in range(left + 1, right):
                best = min(best, dp[left][first] + dp[first][right])
            dp[left][right] = best + points[right] - points[left]
    return dp[0][size - 1]


# ==================== follow-up 4 ====================
# return the burst order -> keep the best last per interval, emit both halves then it

# positions of nums in bursting order. T: O(n^3), S: O(n^2)
def burst_order(nums):
    vals = [1]
    for num in nums:
        vals.append(num)
    vals.append(1)
    n = len(vals)
    dp = [[0] * n for _ in range(n)]
    # pick[left][right] = the balloon burst last inside (left, right)
    pick = [[-1] * n for _ in range(n)]
    for gap in range(2, n):
        for left in range(n - gap):
            right = left + gap
            for last in range(left + 1, right):
                burst_last = vals[left] * vals[last] * vals[right]
                coins = dp[left][last] + burst_last + dp[last][right]
                if pick[left][right] == -1 or coins > dp[left][right]:
                    dp[left][right] = coins
                    pick[left][right] = last

    order = []

    def emit(left, right):
        if right - left < 2:
            return
        last = pick[left][right]
        emit(left, last)
        emit(last, right)
        # vals is shifted by one against nums
        order.append(last - 1)

    emit(0, n - 1)
    return order


# ==================== tests ====================


def test(label, nums, want):
    ok = max_coins(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [5], 5)
    test("two", [2, 3], 9)
    test("three", [2, 3, 4], 36)
    test("zero-inside", [4, 0, 2], 12)


main()

# follow-up:
# 1. why "last", not "first" -> a first burst joins the neighbors, the halves interact
# 2. min cost to cut a stick (LC 1547) -> same DP over sorted cut points, pick first cut
# 3. matrix chain multiplication -> same shape, split cost = dims[l] * dims[k] * dims[r]
# 4. return the burst order -> keep the best last per interval, emit both halves then it
