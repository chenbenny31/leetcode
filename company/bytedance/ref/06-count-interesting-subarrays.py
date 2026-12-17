# 06 · Count of Interesting Subarrays (ByteDance MLE / RS / RE round 3, 1point3acres
# 1180698, 2025 Q4) — LC 2845 (the report says "a variant"; the change is unknown)
# cnt = number of positions in a subarray with nums[pos] % modulo == k. A subarray is
# interesting when cnt % modulo == k. Count the interesting subarrays.
#
# clarify:
# k = 0 -> subarrays with cnt = 0 count too
# answer size -> up to n * (n + 1) / 2, use long long in C++


# T: O(n), S: O(min(n, modulo))
# core idea: count earlier prefixes with remainder (hits - k) % modulo.
def count_interesting(nums, modulo, k):
    # freq[r] = how many prefixes so far have (hit count % modulo) == r
    freq = {0: 1}  # empty prefix before index 0
    hits = 0
    total = 0
    for val in nums:
        if val % modulo == k:
            hits += 1

        # Count earlier prefixes first so k = 0 never counts an empty subarray.
        need = (hits - k + modulo) % modulo
        total += freq.get(need, 0)

        rem = hits % modulo
        freq[rem] = freq.get(rem, 0) + 1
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
