# problem:
# LC 1901 Find a Peak Element II
# Return coordinates of a cell larger than all orthogonal neighbors

# clarify:
# adjacent cells -> unequal

# design:
# binary search on cols: max of col mid, move to larger neighbor


# returns [r, c] of a peak; neighbors differ, outside = -1
# T: O(m*log(n+1)), S: O(1)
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


def test(label, grid, want):
    ok = list(find_peak_grid(grid)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("grid", [[1, 2], [3, 5]], [1, 1])
    test("one-row", [[3, 2, 1]], [0, 0])


main()


# follow-up:
# 1. tall matrix -> binary search rows
# 2. related problem -> binary-search/must/find-peak-element.py
