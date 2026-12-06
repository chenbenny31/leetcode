"""
nums: uniq vals, sorted ascend, rotated at some pivot
return the idx of target or -1

clarify:
    could not rotate
    empty -> -1
"""

# at mid, either [lo, mid] or [mid, hi] is sorted, if target in sorted half goes there, else the other
# T: O(log n), S: O(1)
def search(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:  # [lo, mid] sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # [mid, hi] sorted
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

# dup -> if nums[lo]==nums[mid]==nums[hi], shrink both lo/hi
# find the min -> comp nums[mid] with nums[hi]
# pivot first -> find mid idx first -> this search
