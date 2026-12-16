# 31 · Total Hamming Distance (LC 477, Medium) — Bit counting
# Adapted from select/py/extend/16-bit-math-matrix/06-total-hamming-distance.py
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


# core idea: each bit contributes the count of previous values with the opposite bit.
# T: O(31n), S: O(31) excluding output
def hamming_totals(nums):
    ones = [0] * 31
    total = 0
    out = []
    for i, value in enumerate(nums):
        for bit in range(31):
            if value & (1 << bit):
                total += i - ones[bit]
                ones[bit] += 1
            else:
                total += ones[bit]
        out.append(total)
    return out
