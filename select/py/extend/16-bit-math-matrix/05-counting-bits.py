# LC 338 Counting Bits (Easy) — DP on i >> 1
# for every i in [0, n], return the num of 1 bits in i
#
# clarify:
# n >= 0; n = 0 -> [0]
# the output includes n -> len n + 1
# builtin popcount -> not wanted, reuse smaller answers


# core idea: i has the bits of i // 2 plus its own lowest bit
# T: O(n), S: O(n) for the output
def count_bits(n):
    # bits[i] = num of set bits in i
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


# ==================== follow-up 1 ====================
# other recurrence -> bits[i] = bits[i & (i - 1)] + 1 (drops the lowest 1)

def count_bits_drop(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i & (i - 1)] + 1
    return bits


# ==================== follow-up 3 ====================
# sort by num of set bits (LC 1356) -> key (bits, val)

def sort_by_bits(nums):
    if not nums:
        return []
    largest = 0
    for num in nums:
        largest = max(largest, num)
    bits = count_bits(largest)
    return sorted(nums, key=lambda val: (bits[val], val))


# ==================== tests ====================


def test(label, n, want):
    ok = count_bits(n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero", 0, [0])
    test("five", 5, [0, 1, 1, 2, 1, 2])
    test("eight", 8, [0, 1, 1, 2, 1, 2, 2, 3, 1])


main()

# follow-up:
# 1. other recurrence -> bits[i] = bits[i & (i - 1)] + 1 (drops the lowest 1)
# 2. one num only (LC 191) -> val &= val - 1 once per set bit: 04-bit-ops
# 3. sort by num of set bits (LC 1356) -> key (bits, val)
