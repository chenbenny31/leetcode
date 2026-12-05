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

# float: target + 1 needs int, write upper_bound
# count of target -> last - first + 1
# first bad version -> true/false predicate
# lib: bisect_left(nums, t), bisect_right(nums, t) - 1
