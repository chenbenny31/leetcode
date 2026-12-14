# LC 136 Single Number (Easy) — XOR cancels pairs
# every num appears twice except one; return it in O(n) time, O(1) space
#
# clarify:
# exactly one single, the rest exactly twice -> plain XOR works
# negative values -> ok, XOR works on any bits
# empty input -> assume non-empty
# the rest appear 3 times? -> follow-up (LC 137)

INT_MAX = 2**31 - 1
# the low 32 bits; C++ ints need no mask
MASK = 2**32 - 1


# core idea: XOR all; a ^ a = 0 and 0 ^ a = a in any order, so pairs cancel
# T: O(n), S: O(1)
def single_number(nums):
    single = 0
    for num in nums:
        single ^= num
    return single


# ==================== follow-up 1 ====================
# others appear 3 times (LC 137) -> per bit, cnt the set bits mod 3

# T: O(32n), S: O(1)
def single_number_thrice(nums):
    res = 0
    for bit in range(32):
        cnt = 0
        for num in nums:
            cnt += (num >> bit) & 1
        if cnt % 3:
            res |= 1 << bit
    # bit 31 set = negative in 32 bits
    if res > INT_MAX:
        res -= 2**32
    return res


# ==================== follow-up 2 ====================
# two singles (LC 260) -> xor all; split by the lowest set bit, xor each group

# C++: take the low bit of an unsigned, -INT_MIN overflows
def two_singles(nums):
    both = 0
    for num in nums:
        both ^= num
    # a bit where the two singles differ
    low = both & -both
    first = 0
    second = 0
    for num in nums:
        if num & low:
            first ^= num
        else:
            second ^= num
    return [first, second]


# ==================== follow-up 3 ====================
# majority element (LC 169) -> Boyer-Moore voting: another value cancels a vote

# a value on more than half the positions must exist. T: O(n), S: O(1)
def majority_element(nums):
    candidate = 0
    votes = 0
    for num in nums:
        if votes == 0:
            candidate = num
        if num == candidate:
            votes += 1
        else:
            votes -= 1
    return candidate


# ==================== follow-up 4 ====================
# missing number (LC 268) -> xor of 0..n and all values

# nums holds n distinct values out of 0..n
def missing_number(nums):
    res = len(nums)
    for i in range(len(nums)):
        res ^= i ^ nums[i]
    return res


# ==================== follow-up 6 ====================
# reverse bits (LC 190) -> 32 times: result <<= 1, add the low bit, val >>= 1

def reverse_bits(val):
    result = 0
    for _ in range(32):
        result <<= 1
        result |= val & 1
        val >>= 1
    return result


# ==================== follow-up 7 ====================
# sum without + (LC 371) -> xor = sum without carry, (a & b) << 1 = carry; repeat

def get_sum(a, b):
    a &= MASK
    b &= MASK
    while b:
        carry = ((a & b) << 1) & MASK
        a ^= b
        b = carry
    if a > INT_MAX:
        return ~(a ^ MASK)
    return a


# ==================== follow-up 8 ====================
# reverse integer (LC 7) -> pop digits with % 10; check the limit before * 10 + digit

# 0 when the result leaves 32 bits
def reverse_integer(val):
    sign = 1
    limit = INT_MAX
    if val < 0:
        sign = -1
        limit = INT_MAX + 1
    # work on the magnitude: % and // of a negative differ from C++
    rest = abs(val)
    result = 0
    while rest:
        digit = rest % 10
        rest //= 10
        if result > (limit - digit) // 10:
            return 0
        result = result * 10 + digit
    return sign * result


# ==================== follow-up 9 ====================
# sorted array, one single (LC 540) -> binary search for the first broken pair

# T: O(log n), S: O(1)
def single_in_sorted(nums):
    # pair k = positions 2k, 2k + 1; pairs before the single match
    lo = 0
    hi = len(nums) // 2
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[2 * mid] == nums[2 * mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return nums[2 * lo]


# ==================== tests ====================


def test(label, nums, want):
    ok = single_number(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [4, 9, 4], 9)
    test("alone", [7], 7)
    test("negative", [-3, 5, 5, 8, 8], -3)


main()

# follow-up:
# 1. others appear 3 times (LC 137) -> per bit, cnt the set bits mod 3
# 2. two singles (LC 260) -> xor all; split by the lowest set bit, xor each group
# 3. majority element (LC 169) -> Boyer-Moore voting: another value cancels a vote
# 4. missing number (LC 268) -> xor of 0..n and all values
# 5. num of 1 bits (LC 191) -> val &= val - 1, cnt the steps: 04-bit-ops
# 6. reverse bits (LC 190) -> 32 times: result <<= 1, add the low bit, val >>= 1
# 7. sum without + (LC 371) -> xor = sum without carry, (a & b) << 1 = carry; repeat
# 8. reverse integer (LC 7) -> pop digits with % 10; check the limit before * 10 + digit
# 9. sorted array, one single (LC 540) -> binary search for the first broken pair
