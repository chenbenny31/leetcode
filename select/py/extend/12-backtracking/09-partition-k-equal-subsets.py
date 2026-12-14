# LC 698 Partition to K Equal Sum Subsets (Medium) — backtracking into k buckets
# return if positive nums split into k non-empty subsets with equal sums
#
# clarify:
# values positive -> bucket sums only grow, prune at target
# n small (<= 16) -> exponential search ok
# 1 <= k <= n -> no divide by 0
# only yes / no -> stop at first success


# core idea: each bucket must reach sum / k; place nums largest first into any that fits,
# skip a bucket with the same sum as an earlier one
# T: O(k^n), S: O(n + k) — each num tries up to k buckets
def can_partition_k_subsets(nums, k):
    total = sum(nums)
    if total % k != 0:
        return False
    target = total // k
    # big nums first: they fail fast
    order = sorted(nums, reverse=True)
    if order[0] > target:
        return False
    # buckets[b] = sum of subset b, never above target
    buckets = [0] * k

    # pos = next num to place
    def dfs(pos):
        if pos == len(order):
            return True
        for bucket in range(k):
            if buckets[bucket] + order[pos] > target:
                continue
            # an earlier bucket with the same sum was already tried: same search again
            tried = False
            for earlier in range(bucket):
                if buckets[earlier] == buckets[bucket]:
                    tried = True
            if tried:
                continue
            buckets[bucket] += order[pos]
            if dfs(pos + 1):
                return True
            buckets[bucket] -= order[pos]
        return False

    # all placed with no bucket above target = every bucket equals target
    return dfs(0)


# ==================== follow-up 2 ====================
# fair cookies (LC 2305) -> same buckets; track the max bucket, keep the min


# T: O(k^n), S: O(n + k)
def distribute_cookies(cookies, k):
    buckets = [0] * k
    best = float("inf")

    def dfs(pos):
        nonlocal best
        if pos == len(cookies):
            best = min(best, max(buckets))
            return
        for child in range(k):
            tried = False
            for earlier in range(child):
                if buckets[earlier] == buckets[child]:
                    tried = True
            if tried or buckets[child] + cookies[pos] >= best:
                continue
            buckets[child] += cookies[pos]
            dfs(pos + 1)
            buckets[child] -= cookies[pos]

    dfs(0)
    return best


# ==================== follow-up 3 ====================
# bitmask DP -> dp[mask] = sum in the open bucket once mask is placed


# T: O(n * 2^n), S: O(2^n)
def can_partition_bitmask(nums, k):
    total = sum(nums)
    if total % k != 0:
        return False
    target = total // k
    n = len(nums)
    # -1 = mask not reachable
    dp = [-1] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        if dp[mask] < 0:
            continue
        for i in range(n):
            if mask & (1 << i) or dp[mask] + nums[i] > target:
                continue
            # a full bucket wraps to 0 and the next one opens
            dp[mask | (1 << i)] = (dp[mask] + nums[i]) % target
    return dp[(1 << n) - 1] == 0


# ==================== tests ====================


def test(label, nums, k, want):
    ok = can_partition_k_subsets(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("three-buckets", [1, 3, 2, 2, 3, 1], 3, True)
    test("sum-not-divisible", [1, 2, 4], 2, False)
    test("number-over-target", [5, 1, 1, 1], 2, False)
    test("divisible-but-stuck", [3, 3, 3, 3], 3, False)


main()

# follow-up:
# 1. matchsticks to square (LC 473) -> same function with k = 4
# 2. fair cookies (LC 2305) -> same buckets; track the max bucket, keep the min
# 3. bitmask DP -> dp[mask] = sum in the open bucket once mask is placed, O(n * 2^n)
# 4. two subsets only (LC 416) -> 0/1 knapsack to total / 2 (13-dp/07)
