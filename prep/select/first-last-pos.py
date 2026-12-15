"""
sorted nums ascending, return [first-idx, last-idx] of target or [-1, -1]

clarify:
    can have dup
    empty -> [-1, -1]
"""

# first idx with nums[i] >= target
def lower_bound(nums, target):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

def search_range(nums, target):
    first = lower_bound(nums, target)
    if first == len(nums) or nums[first] != target:  # prune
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

def upper_bound(nums, target):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo

# first good version
def first_true(lo, hi, is_good):
    while lo < hi:
        mid = (lo + hi) // 2
        if not is_good(mid):
            lo = mid + 1
        else:
            hi = mid
    return lo

# search 2d-matrix sorted list of r * c
def search_matrix(matrix, target):
    m = len(matrix)
    n = len(matrix[0])
    lo = 0
    hi = m * n
    while lo < hi:
        mid = (lo + hi) // 2
        if matrix[mid // n][mix % n] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo < m * n and matrix[lo // n][lo % n] == target
