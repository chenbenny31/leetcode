"""
count the contiguous non-empty subarr whose sum is k

clarify:
    neg-vals, 0 allowed -> no sliding-window
    k = 0 allowed
    empty subarr ignore
"""

from collections import defaultdict

# sum(i..j) = prefix(j) - prefix(i - 1), hash-map: prefix to count, init with {0: 1}
# T: O(n), S: O(n)
def subarray_sum(nums, k):
    precnt = defaultdict(int)
    precnt[0] = 1
    presum = 0
    count = 0

    for num in nums:
        presum += num
        count += precnt.get(presum - k, 0)
        precnt[presum] += 1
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
