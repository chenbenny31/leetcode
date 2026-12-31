# problem:
# LC 540 Single Element in a Sorted Array (Medium)
# the one value that appears once among pairs, in O(log n) time and O(1) space

# clarify:
# others -> assumed to appear exactly twice, so n is odd
# single at either end -> found
# n = 1 -> that value

# design:
# binary search on idx parity
# binary search for the first broken pair


# T: O(log n), S: O(1)
def single_in_sorted(nums):
    # pair k = positions 2k, 2k + 1; pairs before the single match
    lo = 0
    hi = len(nums) // 2
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[2 * mid] == nums[2 * mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return nums[2 * lo]


def test(label, nums, want):
    got = single_in_sorted(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [1, 1, 2, 3, 3], 2)
    test("first", [1, 2, 2], 1)
    test("last", [1, 1, 2, 2, 3], 3)
    test("single", [7], 7)


main()


# follow-up:
# 1. all others repeated k times -> binary search aligned groups
# 2. related problem -> bit-math-matrix/must/single-number.py
