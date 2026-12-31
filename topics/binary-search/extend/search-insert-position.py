# problem:
# LC 35 Search Insert Position
# Find target or the index at which it belongs in sorted nums

# clarify:
# insertion at end -> return length

# design:
# find the first value greater than or equal to target


# T: O(log(n+1)), S: O(1)
def search_insert(nums, target):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def test(label, nums, target, want):
    ok = search_insert(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("between", [2, 4], 3, 1)
    test("end", [2, 4], 5, 2)
    test("exact", [2, 4], 2, 0)


main()


# follow-up:
# 1. after duplicates -> search for the first strictly larger value
# 2. related problem -> binary-search/must/first-last-position.py
