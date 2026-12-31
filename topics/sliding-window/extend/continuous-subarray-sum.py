# problem:
# LC 523 Continuous Subarray Sum (Medium)
# true if some subarray of len >= 2 has a sum that is a multiple of k

# clarify:
# nums non-negative, k >= 1 -> yes, % stays non-negative
# sum 0 counts? -> yes, 0 is a multiple of k

# design:
# prefix sum remainders
# two prefixes with the same remainder mod k differ by a multiple of k


# T: O(n), S: O(min(n, k))
def check_subarray_sum(nums, k):
    first = {0: -1}
    rem = 0
    for i, x in enumerate(nums):
        rem = (rem + x) % k
        if rem not in first:
            first[rem] = i
        elif i - first[rem] >= 2:
            return True
    return False


def test(label, nums, k, want):
    got = check_subarray_sum(nums, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("inner-pair", [23, 2, 4, 6], 6, True)
    test("len-one-only", [6, 1], 6, False)
    test("two-zeros", [0, 0], 5, True)
    test("from-start", [1, 4], 5, True)


main()


# follow-up:
# 1. cnt subarrays with sum divisible by k -> map remainder -> cnt, add it on each hit
# 2. count all -> count earlier matching remainders excluding length one
# 3. k = 0 -> look for equal prefix sums
