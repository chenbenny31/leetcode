# LC 152 Maximum Product Subarray (Medium) — Kadane with max and min
# return the largest product of a non-empty contiguous subarray of nums (may contain
# negatives and zeros)
#
# clarify:
# subarray -> non-empty, contiguous
# nums non-empty -> nums[0] is safe
# all negative single element -> itself
# overflow -> the answer fits 32 bits per the statement; else C++ long long


# core idea: track the max and min product ending here; a negative swaps them
# T: O(n), S: O(1)
def max_product(nums):
    # largest / smallest product of a subarray ending at the cur element
    max_here = nums[0]
    min_here = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        num = nums[i]
        # times a negative, the smallest product becomes the largest
        if num < 0:
            max_here, min_here = min_here, max_here
        # num alone restarts the subarray (e.g. after a zero)
        max_here = max(num, max_here * num)
        min_here = min(num, min_here * num)
        best = max(best, max_here)
    return best


# ==================== follow-up 2 ====================
# return the subarray -> keep where max_here and min_here started, swap them together


# [start, end] of one best subarray. T: O(n), S: O(1)
def max_product_range(nums):
    max_here = nums[0]
    min_here = nums[0]
    max_start = 0
    min_start = 0
    best = nums[0]
    best_range = [0, 0]
    for i in range(1, len(nums)):
        num = nums[i]
        if num < 0:
            max_here, min_here = min_here, max_here
            max_start, min_start = min_start, max_start
        if num > max_here * num:
            max_here = num
            max_start = i
        else:
            max_here *= num
        if num < min_here * num:
            min_here = num
            min_start = i
        else:
            min_here *= num
        if max_here > best:
            best = max_here
            best_range = [max_start, i]
    return best_range


# ==================== follow-up 3 ====================
# longest subarray with a positive product (LC 1567) -> lengths pos / neg ending here


# T: O(n), S: O(1)
def get_max_len(nums):
    # len of the longest subarray ending here with a positive / negative product
    pos = 0
    neg = 0
    best = 0
    for num in nums:
        if num == 0:
            pos = 0
            neg = 0
            continue
        if num < 0:
            pos, neg = neg, pos
            # pos came from neg: 0 there means no such subarray
            if pos > 0:
                pos += 1
            neg += 1
        else:
            pos += 1
            if neg > 0:
                neg += 1
        best = max(best, pos)
    return best


# ==================== tests ====================


def test(label, nums, want):
    ok = max_product(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-negatives", [-2, 3, -4], 24)
    test("zero-split", [2, 0, 3, 4], 12)
    test("zero-beats-neg", [-1, 0, -2], 0)
    test("single-negative", [-3], -3)


main()

# follow-up:
# 1. max sum subarray (LC 53) -> only max_here: max(num, max_here + num)
# 2. return the subarray -> keep where max_here and min_here started, swap them together
# 3. longest subarray with a positive product (LC 1567) -> lengths pos / neg ending here
# 4. other method -> prefix and suffix products, reset to 1 after a zero
