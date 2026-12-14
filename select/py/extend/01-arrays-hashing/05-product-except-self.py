# LC 238 Product of Array Except Self (Medium) — prefix product * suffix product
# answer[i] = product of all nums except nums[i]
#
# clarify:
# division allowed? -> no (follow-up)
# output array -> not counted as extra space
# zeros / negatives -> ok, no special case without division
# overflow -> assume every product fits in int (C++ int; Python ints never overflow)


# core idea: write left products into answer, then multiply in a running right product
# T: O(n), S: O(1) extra
def product_except_self(nums):
    n = len(nums)
    # after pass 1: answer[i] = product of nums[0..i-1]
    answer = [1] * n
    for i in range(1, n):
        answer[i] = answer[i - 1] * nums[i - 1]
    # right = product of nums[i+1..n-1]
    right = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer


# ==================== follow-up 1 ====================
# division allowed -> total / nums[i]; by zero cnt: 0, 1 (only that slot != 0), 2+

# T: O(n), S: O(1) extra
def product_except_self_division(nums):
    zeros = 0
    # product of the non-zero nums
    total = 1
    for num in nums:
        if num == 0:
            zeros += 1
        else:
            total *= num
    n = len(nums)
    answer = [0] * n
    for i in range(n):
        if zeros == 0:
            # the division is exact, so // is safe with negatives too
            answer[i] = total // nums[i]
        elif zeros == 1 and nums[i] == 0:
            answer[i] = total
    return answer


# ==================== follow-up 2 ====================
# clearer O(n) space -> prefix[i] and suffix[i] arrays, answer[i] = their product

# T: O(n), S: O(n)
def product_except_self_arrays(nums):
    n = len(nums)
    # prefix[i] = product of nums[0..i-1], suffix[i] = product of nums[i+1..n-1]
    prefix = [1] * n
    suffix = [1] * n
    for i in range(1, n):
        prefix[i] = prefix[i - 1] * nums[i - 1]
    for i in range(n - 2, -1, -1):
        suffix[i] = suffix[i + 1] * nums[i + 1]
    answer = [0] * n
    for i in range(n):
        answer[i] = prefix[i] * suffix[i]
    return answer


# ==================== tests ====================


def test(label, nums, want):
    ok = product_except_self(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("basic", [2, 3, 4], [12, 8, 6])
    test("one-zero", [2, 0, 3], [0, 6, 0])
    test("two-zeros", [0, 2, 0], [0, 0, 0])
    test("negative", [-1, 2], [2, -1])


main()

# follow-up:
# 1. division allowed -> total / nums[i]; by zero cnt: 0, 1 (only that slot != 0), 2+
# 2. clearer O(n) space -> prefix[i] and suffix[i] arrays, answer[i] = their product
# 3. products too big for int -> long long, or take % mod in both passes (no division)
