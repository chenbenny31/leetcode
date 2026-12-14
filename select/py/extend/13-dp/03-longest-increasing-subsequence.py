# LC 300 Longest Increasing Subsequence (Medium) — O(n^2) DP / tails + lower bound
# return len of the longest strictly increasing subsequence of nums
#
# clarify:
# strict or non-decreasing? -> strict; non-decreasing -> upper bound instead
# subsequence, not subarray -> gaps allowed
# empty input -> 0
# len only? -> yes; the sequence itself -> follow-up


# first pos with nums[pos] >= val, len(nums) if none
def lower_bound(nums, val):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < val:
            lo = mid + 1
        else:
            hi = mid
    return lo


# solution 1: O(n^2) DP; easy to rebuild the sequence or change the condition
# core idea: dp[i] = 1 + max dp[j] over j < i with nums[j] < nums[i]; answer = max dp[i]
# T: O(n^2), S: O(n)
def length_of_lis(nums):
    n = len(nums)
    # dp[i] = LIS len ending at nums[i]
    dp = [1] * n
    best = 0
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
        best = max(best, dp[i])
    return best


# solution 2: tails + binary search; use it when n is large
# core idea: keep the min tail per len (sorted); num replaces the first tail >= num, else
# extends
# T: O(n log n), S: O(n)
def length_of_lis_tails(nums):
    # tails[k] = smallest tail of any increasing subsequence of len k + 1
    tails = []
    for num in nums:
        # first tail >= num (>= keeps it strictly increasing)
        pos = lower_bound(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


# ==================== follow-up 1 ====================
# print one LIS -> parent[i] = the j that set dp[i]; walk back from the best, reverse


# T: O(n^2), S: O(n)
def find_lis(nums):
    n = len(nums)
    if n == 0:
        return []
    dp = [1] * n
    parent = [-1] * n
    best = 0
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                parent[i] = j
        if dp[i] > dp[best]:
            best = i
    result = []
    while best != -1:
        result.append(nums[best])
        best = parent[best]
    result.reverse()
    return result


# ==================== follow-up 2 ====================
# non-decreasing -> replace the first tail > num (upper bound)


# T: O(n log n), S: O(n)
def length_of_non_decreasing(nums):
    tails = []
    for num in nums:
        lo = 0
        hi = len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] <= num:
                lo = mid + 1
            else:
                hi = mid
        if lo == len(tails):
            tails.append(num)
        else:
            tails[lo] = num
    return len(tails)


# ==================== follow-up 3 ====================
# Russian doll (LC 354) -> sort width asc, height DESC on ties; LIS on the heights


# T: O(n log n), S: O(n)
def max_envelopes(envelopes):
    # equal widths come tallest first, so they never chain
    order = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    heights = []
    for _, height in order:
        heights.append(height)
    return length_of_lis_tails(heights)


# ==================== follow-up 4 ====================
# longest str chain (LC 1048) -> sort by len; dp[word] = 1 + best dp with 1 char deleted


# T: O(n * (log n + L^2)), S: O(n * L)
def longest_str_chain(words):
    # dp[word] = longest chain ending at word
    dp = {}
    best = 0
    for word in sorted(words, key=len):
        cur = 1
        for i in range(len(word)):
            prev = word[:i] + word[i + 1:]
            if prev in dp:
                cur = max(cur, dp[prev] + 1)
        dp[word] = cur
        best = max(best, cur)
    return best


# ==================== follow-up 5 ====================
# cnt of LIS (LC 673) -> a second dp: num of ways to reach len dp[i]


# T: O(n^2), S: O(n)
def find_number_of_lis(nums):
    n = len(nums)
    dp = [1] * n
    ways = [1] * n
    best = 0
    for i in range(n):
        for j in range(i):
            if nums[j] >= nums[i]:
                continue
            if dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                ways[i] = ways[j]
            elif dp[j] + 1 == dp[i]:
                ways[i] += ways[j]
        best = max(best, dp[i])
    total = 0
    for i in range(n):
        if dp[i] == best:
            total += ways[i]
    return total


# ==================== tests ====================


def test(label, nums, want):
    ok = length_of_lis(nums) == want and length_of_lis_tails(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("replace-tail", [3, 1, 2, 4], 3)
    test("zigzag", [1, 5, 2, 6, 3, 7], 4)
    test("dups-strict", [2, 2, 3, 3], 2)
    test("decreasing", [3, 2, 1], 1)


main()

# follow-up:
# 1. print one LIS -> parent[i] = the j that set dp[i]; walk back from the best, reverse
# 2. non-decreasing -> replace the first tail > num (upper bound)
# 3. Russian doll (LC 354) -> sort width asc, height DESC on ties; LIS on the heights
# 4. longest str chain (LC 1048) -> sort by len; dp[word] = 1 + best dp, 1 char deleted
# 5. cnt of LIS (LC 673) -> a second dp: num of ways to reach len dp[i]
# 6. watch time -> dp[i] = time[i] + best dp[j] with j < i, time[j] + time[i] <= cap
