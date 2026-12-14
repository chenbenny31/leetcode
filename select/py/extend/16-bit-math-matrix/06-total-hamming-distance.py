# LC 477 Total Hamming Distance (Medium) — cnt the ones per bit position
# return the sum of Hamming distances over all pairs of nums (0 <= nums[i] < 2^31)
#
# clarify:
# pairs -> unordered, each once
# values -> non-negative, below 2^31
# fewer than 2 nums -> 0
# overflow -> under the LC limits the answer fits in a C++ int


# core idea: at each bit every (one, zero) pair differs: add ones * zeros
# T: O(31n), S: O(1)
def total_hamming_distance(nums):
    n = len(nums)
    total = 0
    for bit in range(31):
        # nums with this bit set
        ones = 0
        for num in nums:
            ones += (num >> bit) & 1
        total += ones * (n - ones)
    return total


# ==================== follow-up 2 ====================
# sum of a ^ b over all pairs -> the same cnt, each pair adds 1 << bit

# C++: long long
def total_xor_sum(nums):
    n = len(nums)
    total = 0
    for bit in range(31):
        ones = 0
        for num in nums:
            ones += (num >> bit) & 1
        total += ones * (n - ones) * (1 << bit)
    return total


# ==================== tests ====================


def test(label, nums, want):
    ok = total_hamming_distance(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [1, 2, 3], 4)
    test("high-bit", [0, 1 << 30], 1)
    test("all-equal", [7, 7, 7], 0)
    test("single", [5], 0)


main()

# follow-up:
# 1. brute force -> popcount(a ^ b) for every pair, O(32 * n^2); per-bit drops the pairs
# 2. sum of a ^ b over all pairs -> the same cnt, each pair adds 1 << bit
