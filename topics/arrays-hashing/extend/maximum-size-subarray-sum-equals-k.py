# problem:
# LC 325 Maximum Size Subarray Sum Equals K
# Find the longest contiguous subarray summing to k

# clarify:
# no match -> zero

# design:
# first[p] = first idx of prefix p; j - first[p - k]


# T: O(n), S: O(n)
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


def test(label, nums, k, want):
    ok = max_len_sum_k(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero-prefix", [1, -1, 2], 2, 3)
    test("miss", [1], 2, 0)


main()


# follow-up:
# 1. count matches -> store prefix frequencies
# 2. related problem -> arrays-hashing/must/subarray-sum-k.py
