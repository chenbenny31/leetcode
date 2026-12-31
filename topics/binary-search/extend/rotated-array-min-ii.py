# problem:
# LC 154 Find Minimum in Rotated Sorted Array II (Hard)
# minimum of a rotated sorted array that may hold dups

# clarify:
# dup values -> allowed, a tie only shrinks the range by one
# all equal -> that value, in O(n)
# not rotated -> nums[0]
# empty input -> assumed n >= 1

# design:
# binary search, shrink on tie
# nums[mid] == nums[hi]: hi -= 1 (safe, a copy remains)


# T: O(log n) average, O(n) worst case (all equal); S: O(1)
def find_min_dups(nums):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        elif nums[mid] < nums[hi]:
            hi = mid
        else:
            hi -= 1
    return nums[lo]


def test(label, nums, want):
    got = find_min_dups(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("dups-at-ends", [2, 2, 0, 1, 2], 0)
    test("min-hidden-by-dups", [3, 3, 1, 3], 1)
    test("all-equal", [1, 1], 1)
    test("not-rotated", [1, 3, 5], 1)


main()


# follow-up:
# 1. distinct values -> drop the ambiguous equality branch
# 2. related problem -> binary-search/must/rotated-array-min.py
