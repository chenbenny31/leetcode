# 06 · Count of Interesting Subarrays (ByteDance MLE / RS / RE round 3, 1point3acres
# 1180698, 2025 Q4) — LC 2845 (the report says "a variant"; the change is unknown)
# cnt = number of positions in a subarray with nums[pos] % modulo == k. A subarray is
# interesting when cnt % modulo == k. Count the interesting subarrays.
#
# clarify:
# k = 0 -> subarrays with cnt = 0 count too
# answer size -> up to n^2 / 2, Python ints are fine
# core idea: prefix count of hits; (prefix[r] - prefix[l]) % m == k -> look up
# prefix[l] % m == (prefix[r] - k) % m in a frequency map.


# One pass. T: O(n), S: O(min(n, modulo)).
def count_interesting(nums, modulo, k):
    # freq[r] = how many prefixes so far have (hit count % modulo) == r
    freq = {0: 1}
    prefix = 0
    total = 0
    for val in nums:
        if val % modulo == k:
            prefix += 1
        total += freq.get((prefix - k) % modulo, 0)
        key = prefix % modulo
        freq[key] = freq.get(key, 0) + 1
    return total


def test(label, nums, modulo, k, want):
    print(label, "PASS" if count_interesting(nums, modulo, k) == want else "FAIL")


def main():
    test("lc-example-1", [3, 2, 4], 2, 1, 3)
    test("lc-example-2-k0", [3, 1, 9, 6], 3, 0, 2)
    test("single", [1], 2, 1, 1)


main()

# follow-up:
# 1. "cnt % m == k" with a different hit rule -> only the `if` changes
# 2. count subarrays whose SUM % m == k -> same map over prefix sums (LC 974 family)
