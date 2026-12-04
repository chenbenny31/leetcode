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
