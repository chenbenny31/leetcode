# 08 · Search in Rotated Sorted Array (LC 33, Medium) — binary search
# ByteDance 27NG SRE round 1 (1point3acres 1200437, 2026-12)
# Adapted from select/py/must/04-binary-search/02-search-rotated-array.py
# nums: distinct values, sorted ascending, then rotated at an unknown pivot.
# return the idx of target or -1, in O(log n)
#
# clarify:
# distinct values -> yes (duplicates are LC 81)
# not rotated at all -> works the same
# empty -> -1


# T: O(log n), S: O(1)
# core idea: use the sorted half to decide which half can contain the target.
def search(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid

        # Check the left half first. A single element counts as sorted.
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
            continue

        # Otherwise the right half is sorted.
        if nums[mid] < target <= nums[hi]:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ==================== tests ====================


def test(label, nums, target, want):
    ok = search(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 1, -1)
    test("one-hit", [1], 1, 0)
    test("one-miss", [1], 2, -1)
    test("not-rotated", [1, 2, 3], 3, 2)
    test("in-left-part", [4, 5, 1, 2], 5, 1)
    test("in-right-part", [4, 5, 1, 2], 2, 3)
    test("lo-equals-mid", [3, 1], 1, 1)
    test("missing", [4, 5, 1, 2], 3, -1)


main()


# ==================== follow-up 1 ====================
# duplicates (LC 81)

# T: O(n), S: O(1)  # worst case with duplicates
# core idea: shrink both ends when nums[lo] == nums[mid] == nums[hi].
def search_with_dups(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return True

        # Both endpoints match the failed midpoint, so we can discard them.
        if nums[lo] == nums[mid] == nums[hi]:
            lo += 1
            hi -= 1
            continue

        # Check the left half first. A single element counts as sorted.
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
            continue

        # Otherwise the right half is sorted.
        if nums[mid] < target <= nums[hi]:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


# ==================== follow-up 2 ====================
# find the min (LC 153)

# T: O(log n), S: O(1)
# core idea: compare nums[mid] with nums[hi] to locate the smaller run.
def find_min(nums):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        # Keep mid as a candidate unless the minimum must be to its right.
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


# follow-up:
# 3. pivot first -> find the min idx, then a plain binary search on one side
