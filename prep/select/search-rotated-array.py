"""
nums of uniq vals, sorted ascend then rorated at unknown pivot
return the idx of target or -1 if none

clarify:
    uniq vals
    not rotated at all -> allowed
    empty arr -> -1
"""

# either [lo, mid] or [mid, hi] is sorted, go that half if target within, else the other
def search(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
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

# with dups, shrink if cannot tell which half is sorted, nums[lo]==nums[mid]==nums[hi]
def search_with_dups(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return True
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

# find the min -> compare nums[mid] with nums[hi]
def find_min(nums):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:  # mid in larger half
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]
