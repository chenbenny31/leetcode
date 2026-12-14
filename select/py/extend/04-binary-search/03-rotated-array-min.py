# LC 153 Find Minimum in Rotated Sorted Array (Medium) — binary search vs right end
# nums is ascending, then rotated; return the minimum in O(log n)
#
# clarify:
# values -> distinct (dups = follow-up, LC 154)
# rotated by 0 -> possible, the array is still sorted
# empty -> assume n >= 1


# core idea: the min stays in [lo, hi]; if nums[mid] > nums[hi] the drop is right of mid,
# else mid is in the lower run
# T: O(log n), S: O(1)
def find_min(nums):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


# ==================== follow-up 2 ====================
# duplicates (LC 154) -> nums[mid] == nums[hi]: hi -= 1 (safe, a copy remains)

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


# ==================== tests ====================


def test(label, nums, want):
    ok = find_min(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("rotated", [5, 6, 1, 2, 3, 4], 1)
    test("not-rotated", [1, 2, 3], 1)
    test("two-elements", [2, 1], 1)
    test("single", [7], 7)


main()

# follow-up:
# 1. why nums[hi], not nums[lo] -> unrotated also has nums[mid] > nums[lo], min is left
# 2. duplicates (LC 154) -> nums[mid] == nums[hi]: hi -= 1 (safe, a copy remains)
# 3. num of rotations -> the pos of the min (lo at the end); distinct values
# 4. search a target (LC 33) -> 02-search-rotated-array
