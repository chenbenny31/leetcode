# problem:
# LC 2035 Partition Array Into Two Arrays to Minimize Sum Difference (Hard)
# split 2n ints into two arrays of n each, minimizing the abs difference of their sums

# clarify:
# sizes -> exactly n each, not any partition
# negative values -> fine
# output -> only the difference, not the two arrays

# design:
# MITM
# take c from the first half, n - c from the second; binary search a match


# T: O(2^n * n), S: O(2^n)
def minimum_difference(nums):
    n = len(nums) // 2

    def groups(start):
        sums = [[] for _ in range(n + 1)]
        for mask in range(1 << n):
            total = 0
            for i in range(n):
                if mask & (1 << i):
                    total += nums[start + i]
            sums[mask.bit_count()].append(total)
        return sums
    left = groups(0)
    right = groups(n)
    total = sum(nums)
    best = float("inf")
    for count in range(n + 1):
        choices = sorted(right[n - count])
        for x in left[count]:
            lo = 0
            hi = len(choices)
            while lo < hi:
                mid = (lo + hi) // 2
                if 2 * (x + choices[mid]) < total:
                    lo = mid + 1
                else:
                    hi = mid
            for j in (lo - 1, lo):
                if 0 <= j < len(choices):
                    best = min(best, abs(total - 2 * (x + choices[j])))
    return best


def test(label, nums, want):
    got = minimum_difference(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("negative-mix", [-3, 1, 2, 4], 2)
    test("two-elements", [5, 8], 3)
    test("cancel-out", [-4, 4], 8)
    test("zero-diff", [1, 2, 3, 4, 5, 5], 0)


main()


# follow-up:
# 1. unequal group sizes -> change target subset size
# 2. recover split -> store masks with sums
