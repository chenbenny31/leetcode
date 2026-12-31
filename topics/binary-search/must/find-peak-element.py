# problem:
# LC 162 Find Peak Element (Medium)
# return pos of any peak (> both neighbors); nums[-1] = nums[n] = -inf; O(log n)

# clarify:
# adjacent values -> differ, so the slope is never flat
# several peaks -> any one is accepted
# ends -> can be peaks
# single element -> pos 0

# design:
# binary search on the slope
# move uphill from mid toward a peak in [lo, hi]


# T: O(log n), S: O(1)
def find_peak_element(nums):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        # mid < hi, so mid + 1 is in range
        if nums[mid] < nums[mid + 1]:
            # rising: climbing right must hit a peak (nums[n] = -inf)
            lo = mid + 1
        else:
            # falling: mid or something left of it is a peak
            hi = mid
    return lo


def test(label, nums, want):
    ok = find_peak_element(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [1, 3, 2], 1)
    test("left-edge", [3, 2, 1], 0)
    test("right-edge", [1, 2], 1)
    test("single", [5], 0)


main()


# ==================== follow-up 1 ====================
# standalone: binary-search/extend/find-a-peak-element-ii.py
# 2D peak (LC 1901) -> binary search on cols: max of col mid, move to larger neighbor

# returns [r, c] of a peak; neighbors differ, outside = -1. T: O(m log n), S: O(1)
def find_peak_grid(grid):
    m = len(grid)
    n = len(grid[0])
    lo = 0
    hi = n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        best = 0
        for r in range(1, m):
            if grid[r][mid] > grid[best][mid]:
                best = r
        if grid[best][mid] < grid[best][mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    best = 0
    for r in range(1, m):
        if grid[r][lo] > grid[best][lo]:
            best = r
    return [best, lo]


# follow-up:
# 2. peak of a mountain array (LC 852) -> same loop, the single peak is the answer
# 3. find in mountain array (LC 1095) -> peak first, then binary search each side
