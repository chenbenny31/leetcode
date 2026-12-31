# problem:
# LC 81 Search in Rotated Sorted Array II
# Decide if a rotated nondecreasing array contains target

# clarify:
# duplicates -> allowed

# design:
# when nums[lo] == nums[mid] == nums[hi], shrink both ends


# LC 81: duplicates allowed, return True / False; worst case O(n), e.g. [1, 1, 1, 2, 1]
# T: O(n), S: O(1)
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


def test(label, nums, target, want):
    ok = search_with_dups(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("duplicates", [2, 2, 0, 2], 0, True)
    test("absent", [1, 1], 3, False)
    test("rotated", [4, 5, 1, 2, 3], 3, True)
    test("pivot", [4, 5, 1, 2, 3], 4, True)
    test("sorted", [1, 2, 3], 1, True)


main()


# follow-up:
# 1. distinct input -> discard a full half every step
# 2. related problem -> binary-search/must/search-rotated-array.py
