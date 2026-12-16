# copy of select/py/must/04-binary-search/02-search-rotated-array.py · reported: ByteDance
# 27NG SRE round 1 (1point3acres 1200437, 2026-12)
# LC 33 Search in Rotated Sorted Array (Medium) — one half is always sorted
# nums: distinct values, sorted ascending, then rotated at an unknown pivot.
# return the idx of target or -1, in O(log n)
#
# clarify:
# distinct values -> yes (duplicates are LC 81)
# not rotated at all -> works the same
# empty -> -1


# core idea: at each mid one of [lo, mid] and [mid, hi] is sorted; if target lies in the
# sorted half's range go there, else go to the other half
# T: O(log n), S: O(1)
def search(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        # <=: when lo == mid the left half is the single cell nums[lo]
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# ==================== follow-up 1 ====================
# duplicates (LC 81) -> when nums[lo] == nums[mid] == nums[hi], shrink both ends

# LC 81: duplicates allowed, return True / False; worst case O(n), e.g. [1, 1, 1, 2, 1]
def search_with_dups(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return True
        # can't tell which half is sorted; both ends are not the target, drop them
        if nums[lo] == nums[mid] == nums[hi]:
            lo += 1
            hi -= 1
        elif nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return False


# ==================== follow-up 2 ====================
# find the min (LC 153) -> compare nums[mid] with nums[hi]

# LC 153: distinct values, not empty; T: O(log n), S: O(1)
def find_min(nums):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        # mid sits in the left (larger) run, so the min is right of mid
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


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

# follow-up:
# 1. duplicates (LC 81) -> when nums[lo] == nums[mid] == nums[hi], shrink both ends
# 2. find the min (LC 153) -> compare nums[mid] with nums[hi]
# 3. pivot first -> find the min idx, then a plain binary search on one side
