# problem:
# LC 34 Find First and Last Position of Element in Sorted Array (Medium)
# nums sorted ascending; return [first idx, last idx] of target, or [-1, -1]

# clarify:
# duplicates -> yes, that is the point
# empty -> [-1, -1]
# O(log n) -> two binary searches

# design:
# first = lower_bound(target); last = lower_bound(target + 1) - 1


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


# T: O(log n), S: O(1)
def search_range(nums, target):
    first = lower_bound(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = lower_bound(nums, target + 1) - 1
    return [first, last]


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
# standalone: binary-search/extend/first-bad-version.py
# first bad version (LC 278) -> binary search for the first true

# Versions 1..n. Once is_bad is true it stays true. Return n + 1 if all are good.
# T: O(log n), S: O(1)
def first_bad_version(n, is_bad):
    lo = 1
    hi = n + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if not is_bad(mid):
            lo = mid + 1
        else:
            hi = mid
    return lo


# ==================== follow-up 5 ====================
# standalone: binary-search/extend/search-2d-matrix.py
# search a 2D matrix (LC 74) -> one sorted list of m * n; (mid // n, mid % n)

# LC 74: each row starts above the last value of the row before. T: O(log(m * n))
def search_matrix(matrix, target):
    m = len(matrix)
    n = len(matrix[0])
    lo = 0
    hi = m * n
    while lo < hi:
        mid = (lo + hi) // 2
        if matrix[mid // n][mid % n] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo < m * n and matrix[lo // n][lo % n] == target


# follow-up:
# 2. count of target -> last - first + 1
# 4. library -> bisect_left(nums, t), bisect_right(nums, t) - 1
