# 31 · Total Hamming Distance (LC 477, Medium) — Bit counting
# Adapted from select/py/extend/16-bit-math-matrix/06-total-hamming-distance.py
# return the sum of Hamming distances over all pairs of nums (0 <= nums[i] < 2^31)
#
# clarify:
# pairs -> unordered, each once
# values -> non-negative, below 2^31
# fewer than 2 nums -> 0
# overflow -> under the LC limits the answer fits in a C++ int


BITS = 31


# T: O(n), S: O(1)  # fixed 31-bit integers
# core idea: at each bit every (one, zero) pair differs: add ones * zeros
def total_hamming_distance(nums):
    n = len(nums)
    total = 0
    for bit in range(BITS):
        # Split the numbers by this bit. Each cross-group pair differs once.
        ones = 0
        for num in nums:
            ones += (num >> bit) & 1
        zeros = n - ones
        total += ones * zeros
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


# ==================== follow-up 1 ====================
# Emit the total after each new nonnegative 31-bit integer.


# T: O(n), S: O(1)  # excluding output
# core idea: each bit contributes the count of previous values with the opposite bit.
def hamming_totals(nums):
    ones = [0] * BITS
    total = 0
    out = []
    for i in range(len(nums)):
        value = nums[i]
        # Only pairs with this new value contribute to the increase.
        for bit in range(BITS):
            if value & (1 << bit):
                zeros = i - ones[bit]
                total += zeros
                ones[bit] += 1
            else:
                total += ones[bit]
        out.append(total)
    return out
