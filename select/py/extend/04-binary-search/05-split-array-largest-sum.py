# LC 410 Split Array Largest Sum (Hard) — binary search on the answer + greedy
# split nums into k non-empty contiguous subarrays so that the largest subarray sum is
# minimized; return that sum
#
# clarify:
# values -> non-negative (the greedy needs it)
# k range -> 1 <= k <= len(nums)
# order -> pieces are contiguous, no reordering
# overflow -> assume the total fits in int (else long long in C++)


# greedy: fewest subarrays so that no subarray sum exceeds cap (cap >= max element)
# T: O(n), S: O(1)
def pieces_needed(nums, cap):
    pieces = 1
    # sum of the current piece
    total = 0
    for num in nums:
        if total + num > cap:
            pieces += 1
            total = 0
        total += num
    return pieces


# core idea: lower-bound template on cap in [max element, total]: pieces <= k is
# monotonic in cap, and fewer than k pieces can always be split further
# T: O(n log(total)), S: O(1)
def split_array(nums, k):
    lo = 0
    hi = 0
    for num in nums:
        lo = max(lo, num)
        hi += num
    while lo < hi:
        mid = (lo + hi) // 2
        if pieces_needed(nums, mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ==================== follow-up 1 ====================
# DP instead -> dp[j][i] = min over split p of max(dp[j-1][p], sum(p..i-1))

# first i values in j parts. T: O(k n^2), S: O(k n)
def split_array_dp(nums, k):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    dp = []
    for _ in range(k + 1):
        dp.append([float("inf")] * (n + 1))
    dp[0][0] = 0
    for j in range(1, k + 1):
        for i in range(j, n + 1):
            # the last part is nums[p..i-1]
            for p in range(j - 1, i):
                largest = max(dp[j - 1][p], prefix[i] - prefix[p])
                dp[j][i] = min(dp[j][i], largest)
    return dp[k][n]


# ==================== tests ====================


def test(label, nums, k, want):
    ok = split_array(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-parts", [1, 2, 3, 4], 2, 6)
    test("one-part", [1, 2, 3, 4], 1, 10)
    test("each-alone", [1, 2, 3, 4], 4, 4)
    test("big-first", [9, 1, 1, 1], 2, 9)


main()

# follow-up:
# 1. DP instead -> dp[j][i] = min over split p of max(dp[j-1][p], sum(p..i-1))
# 2. ship packages within D days (LC 1011) -> same code: cap = ship size, k = D
# 3. min speed within h hours (LC 875) -> same search; 04-koko-bananas
# 4. return the split itself -> run the greedy once more at the answer, record the cuts
# 5. groups need not be contiguous -> backtracking; 09-partition-k-equal-subsets
