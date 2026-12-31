# problem:
# LC 974 Subarray Sums Divisible by K (Medium)
# count the non-empty contiguous subarrays of nums whose sum is divisible by k

# clarify:
# negative values -> the remainder is shifted into [0, k)
# k -> assumed >= 1
# empty subarray -> not counted

# design:
# prefix remainder counts
# key = prefix % k


from collections import defaultdict


# LC 974: two prefixes with the same remainder bound a subarray divisible by k
# T: O(n) average, S: O(min(n, k))
def subarrays_div_by_k(nums, k):
    # seen[right] = num of prefixes so far with prefix % k == right
    seen = defaultdict(int, {0: 1})
    prefix = 0
    count = 0
    for x in nums:
        # Python's % is never negative for k > 0; in C++ / Java add k before the %
        prefix = (prefix + x) % k
        count += seen[prefix]
        seen[prefix] += 1
    return count


def test(label, nums, k, want):
    got = subarrays_div_by_k(nums, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", [4, 5, 0, -2, -3, 1], 5, 7)
    test("lc-ex2", [5], 9, 0)
    test("negative", [-1, 2, 9], 2, 2)


main()


# follow-up:
# 1. exact target -> count prefix minus target
# 2. related problem -> arrays-hashing/must/subarray-sum-k.py
