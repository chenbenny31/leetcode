# LC 53 Maximum Subarray (Medium) — Kadane
# return the largest sum of a non-empty contiguous subarray
#
# clarify:
# all negative -> the largest single value (the subarray is non-empty)
# len >= 1 -> yes


# core idea: the best sum ending at i is either nums[i] alone or the best ending at
# i - 1 plus nums[i]
# T: O(n), S: O(1)
def max_sub_array(nums):
    cur = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        cur = max(nums[i], cur + nums[i])
        best = max(best, cur)
    return best


# ==================== follow-up 1 ====================
# return the subarray -> note the start whenever cur restarts at nums[i]

# the subarray itself: remember where cur last restarted
def max_sub_array_range(nums):
    cur = nums[0]
    cur_start = 0
    best = nums[0]
    best_start = 0
    best_end = 0
    for i in range(1, len(nums)):
        if cur + nums[i] < nums[i]:
            # starting over at i beats extending
            cur = nums[i]
            cur_start = i
        else:
            cur += nums[i]
        if cur > best:
            best = cur
            best_start = cur_start
            best_end = i
    return nums[best_start:best_end + 1]


# ==================== follow-up 2 ====================
# circular (LC 918) -> max(best, total - min subarray), unless all are negative

# LC 918: a wrapping subarray = total - a subarray in the middle, so the best wrap is
# total - the min subarray. If all values are negative that min is the whole array
# (an empty wrap), so return the plain max. T: O(n), S: O(1)
def max_subarray_circular(nums):
    cur_max = nums[0]
    best = nums[0]
    cur_min = nums[0]
    worst = nums[0]
    total = nums[0]
    for i in range(1, len(nums)):
        x = nums[i]
        cur_max = max(x, cur_max + x)
        best = max(best, cur_max)
        cur_min = min(x, cur_min + x)
        worst = min(worst, cur_min)
        total += x
    if best < 0:
        return best
    return max(best, total - worst)


# ==================== follow-up 3 ====================
# max product (LC 152) -> track both max and min ending here

# LC 152: a negative value swaps the largest and the smallest product, so keep both
# T: O(n), S: O(1)
def max_product(nums):
    # largest / smallest product of a subarray ending at i
    hi = nums[0]
    lo = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        x = nums[i]
        new_hi = max(x, hi * x, lo * x)
        new_lo = min(x, hi * x, lo * x)
        hi = new_hi
        lo = new_lo
        best = max(best, hi)
    return best


# ==================== follow-up 4 ====================
# divide and conquer -> best of left half, right half, and across the mid

# LC 53's own follow-up. T: O(n log n), S: O(log n)
def max_sub_array_dc(nums):
    # best sum of a subarray inside nums[lo..hi]
    def solve(lo, hi):
        if lo == hi:
            return nums[lo]
        mid = (lo + hi) // 2

        # across the mid = best suffix of the left half + best prefix of the right
        suffix = nums[mid]
        total = 0
        for i in range(mid, lo - 1, -1):
            total += nums[i]
            suffix = max(suffix, total)
        prefix = nums[mid + 1]
        total = 0
        for i in range(mid + 1, hi + 1):
            total += nums[i]
            prefix = max(prefix, total)
        return max(solve(lo, mid), solve(mid + 1, hi), suffix + prefix)

    return solve(0, len(nums) - 1)


# ==================== tests ====================


def test(label, nums, want):
    ok = max_sub_array(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [5], 5)
    test("all-negative", [-3, -1, -2], -1)
    test("all-positive", [1, 2], 3)
    test("dip-kept", [3, -1, 3], 5)
    test("restart", [1, -5, 2], 2)


main()

# follow-up:
# 1. return the subarray -> note the start whenever cur restarts at nums[i]
# 2. circular (LC 918) -> max(best, total - min subarray), unless all are negative
# 3. max product (LC 152) -> track both max and min ending here
# 4. divide and conquer -> best of left half, right half, and across the mid
# 5. at most one deletion (LC 1186) -> two states ending here: none / one deleted
# 6. 2D max sum submatrix -> fix top and bottom rows, Kadane on the col sums
