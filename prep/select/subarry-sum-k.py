"""
count the contiguous non-empty subarr whose sum is k

clarify:
    neg-vals, 0, allowed -> no sliding-window
    k = 0 allowed
    empty subarr ignore
"""

from collections import defaultdict

# sum(i..j) = prefix(j) - prefix(i - 1), hash-map: prefix to count, init with {0: 1}
# T: O(n), S: O(n)
def subarray_sum(nums, k):
    freq = defaultdict(int)  # freq[presum] = cnt
    freq[0] = 1
    presum = 0
    count = 0

    for num in nums:
        presum += num
        count += freq.get(presum - k, 0)
        freq[presum] += 1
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

# all num pos -> sliding-window with O(1) space
# longest subarray with sum k, hash-map: prefix to first idx
# sum divisible by k -> key = prefix % k

# all nums positive -> sliding-window, T: O(n), S: O(1)
def subarray_sum_positive(nums, k):
    total = 0
    left = 0
    count = 0
    for right in range(len(nums)):
        total += nums[r]
        while total > k and left <= right:
            total -= nums[left]
            left += 1
        if total == k and left <= right:
            count += 1
    return count

# longest subarray with sum k -> first[p] = 1st idx of prefix, T: O(n), S: O(n)
def max_len_sum_k(nums, k):
    # sum(nums[j+1:i+1]) = prefix[i]-prefix[j], len = i-j, for subarr starts 0, need j=-1
    first = {0: -1}  # first[presum] = first idx
    presum = 0
    max_len = 0
    for i in range(len(nums)):
        presum += nums[i]
        if presum - k in first:
            max_len = max(max_len, i - first[presum - k])
        if presum not in first:
            first[presum] = i
    return max_len

# sum div by k, k = presum % k
def subarrays_div_by_k(nums, k):
    freq = defaultdict(int)  # freq[r] = num of remain with prefix % k == r
    freq[0] = 1
    prefix = 0
    count = 0
    for num in nums:
        prefix += num
        remain = prefix % k
        count += freq[remain]
        freq[remain] += 1
    return count
