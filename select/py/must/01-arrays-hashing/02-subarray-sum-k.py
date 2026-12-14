# LC 560 Subarray Sum Equals K (Medium) — prefix sum + count dict
# count the contiguous non-empty subarrays whose sum is k
#
# clarify:
# negatives and zeros -> allowed, so a sliding window does not work
# k = 0 -> counts the subarrays that sum to 0
# empty subarray -> does not count

from collections import defaultdict


# core idea: sum(i..j) = prefix(j) - prefix(i - 1); for each prefix, count the earlier
# prefixes equal to prefix - k. {0: 1} stands for the empty prefix before idx 0
# T: O(n), S: O(n)
def subarray_sum(nums, k):
    # seen[p] = num of prefixes so far whose sum is p
    seen = defaultdict(int, {0: 1})
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        # add after the lookup, so an empty subarray is never counted
        seen[prefix] += 1
    return count


# ==================== follow-up 1 ====================
# all nums positive -> sliding window, O(1) space

# the window sum only grows to the right and shrinks from the left. T: O(n), S: O(1)
def subarray_sum_positive(nums, k):
    total = 0
    left = 0
    count = 0
    for r in range(len(nums)):
        total += nums[r]
        while total > k and left <= r:
            total -= nums[left]
            left += 1
        if total == k and left <= r:
            count += 1
    return count


# ==================== follow-up 2 ====================
# longest subarray with sum k -> first[p] = first idx of prefix p; j - first[p - k]

# LC 325: len of the longest subarray with sum k; T: O(n), S: O(n)
def max_len_sum_k(nums, k):
    # first[p] = first idx whose prefix sum is p; -1 = the empty prefix
    first = {0: -1}
    prefix = 0
    best = 0
    for j in range(len(nums)):
        prefix += nums[j]
        if prefix - k in first:
            best = max(best, j - first[prefix - k])
        # keep only the first idx: the earliest start gives the longest subarray
        if prefix not in first:
            first[prefix] = j
    return best


# ==================== follow-up 3 ====================
# sum divisible by k (LC 974) -> key = prefix % k

# LC 974: two prefixes with the same remainder bound a subarray divisible by k
def subarrays_div_by_k(nums, k):
    # seen[r] = num of prefixes so far with prefix % k == r
    seen = defaultdict(int, {0: 1})
    prefix = 0
    count = 0
    for x in nums:
        # Python's % is never negative for k > 0; in C++ / Java add k before the %
        prefix = (prefix + x) % k
        count += seen[prefix]
        seen[prefix] += 1
    return count


# ==================== tests ====================


def test(label, nums, k, want):
    ok = subarray_sum(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 0, 0)
    test("single-hit", [3], 3, 1)
    test("single-miss", [1], 3, 0)
    test("from-start", [1, 2], 3, 1)
    test("overlapping", [1, 1, 1], 2, 2)
    test("negative", [1, -1, 1], 1, 3)
    test("zero-k", [0, 0], 0, 3)


main()

# follow-up:
# 1. all nums positive -> sliding window, O(1) space
# 2. longest subarray with sum k -> first[p] = first idx of prefix p; j - first[p - k]
# 3. sum divisible by k (LC 974) -> key = prefix % k
# 4. equal 0s and 1s (LC 525) -> 0 counts as -1, longest subarray with sum 0
# 5. submatrices with sum k (LC 1074) -> fix top and bottom rows, this on col sums
