# LC 34 Find First and Last Position of Element in Sorted Array (Medium)
# nums sorted ascending; return [first idx, last idx] of target, or [-1, -1]
#
# clarify:
# duplicates -> yes, that is the point
# empty -> [-1, -1]
# O(log n) -> two binary searches


# first idx i with nums[i] >= x; len(nums) if none. T: O(log n), S: O(1)
def lower_bound(nums, x):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


# core idea: first = lower_bound(target); last = lower_bound(target + 1) - 1
# T: O(log n), S: O(1)
def search_range(nums, target):
    first = lower_bound(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = lower_bound(nums, target + 1) - 1
    return [first, last]


# ==================== follow-up 1 ====================
# floats -> target + 1 needs ints; write upper_bound with <= instead

# first idx i with nums[i] > x; len(nums) if none. Then last = upper_bound(target) - 1
# T: O(log n), S: O(1)
def upper_bound(nums, x):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ==================== follow-up 3 ====================
# first bad version (LC 278) -> same template on a true / false predicate

# the same [lo, hi) template on a check: first x in [lo, hi) with is_good(x), hi if
# none. Needs is_good to be False ... False True ... True over the range
def first_true(lo, hi, is_good):
    while lo < hi:
        mid = (lo + hi) // 2
        if not is_good(mid):
            lo = mid + 1
        else:
            hi = mid
    return lo


# LC 278: versions 1..n, is_bad(v) turns True at the first bad version and stays True
def first_bad_version(n, is_bad):
    return first_true(1, n + 1, is_bad)


# ==================== follow-up 5 ====================
# search a 2D matrix (LC 74) -> one sorted list of R * C; (mid // C, mid % C)

# LC 74: each row starts above the last value of the row before. T: O(log(R * C))
def search_matrix(matrix, target):
    rows = len(matrix)
    cols = len(matrix[0])
    lo = 0
    hi = rows * cols
    while lo < hi:
        mid = (lo + hi) // 2
        if matrix[mid // cols][mid % cols] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo < rows * cols and matrix[lo // cols][lo % cols] == target


# ==================== tests ====================


def test(label, nums, target, want):
    ok = search_range(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 1, [-1, -1])
    test("one-hit", [1], 1, [0, 0])
    test("run", [1, 2, 2, 3], 2, [1, 2])
    test("all-same", [2, 2], 2, [0, 1])
    test("below-all", [2], 1, [-1, -1])
    test("above-all", [2], 3, [-1, -1])
    test("in-a-gap", [1, 3], 2, [-1, -1])


main()

# follow-up:
# 1. floats -> target + 1 needs ints; write upper_bound with <= instead
# 2. count of target -> last - first + 1
# 3. first bad version (LC 278) -> same template on a true / false predicate
# 4. library -> bisect_left(nums, t), bisect_right(nums, t) - 1
# 5. search a 2D matrix (LC 74) -> one sorted list of R * C; (mid // C, mid % C)
