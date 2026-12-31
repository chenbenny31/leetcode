# problem:
# LC 1356 Sort Integers by The Number of 1 Bits
# Sort by popcount, then by numeric value

# clarify:
# input -> bounded nonnegative integers

# design:
# key (bits, val)


def count_bits(n):
    # bits[i] = num of set bits in i
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


# T: O(n*log(n)), S: O(n)
def sort_by_bits(nums):
    if not nums:
        return []
    largest = 0
    for num in nums:
        largest = max(largest, num)
    bits = count_bits(largest)
    return sorted(nums, key=lambda val: (bits[val], val))


def test(label, nums, want):
    ok = sort_by_bits(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ties", [3, 2, 1, 0], [0, 1, 2, 3])
    test("empty", [], [])


main()


# follow-up:
# 1. fixed width -> bucket by popcount before sorting ties
# 2. related problem -> bit-math-matrix/must/counting-bits.py
