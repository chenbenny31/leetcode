# problem:
# LC 1254 Number of Closed Islands
# Count four-connected regions of zeros not touching the border

# clarify:
# visited land -> changed to one

# design:
# flood each component and remember whether any cell touches an edge


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn), S: O(mn)
def closed_island(grid):
    m = len(grid)
    n = len(grid[0])
    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c]:
                continue
            grid[r][c] = 1
            stack = [(r, c)]
            closed = True
            while stack:
                x, y = stack.pop()
                if x in (0, m - 1) or y in (0, n - 1):
                    closed = False
                for dr, dc in DIRS:
                    a = x + dr
                    b = y + dc
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == 0:
                        grid[a][b] = 1
                        stack.append((a, b))
            if closed:
                count += 1
    return count


def test(label, grid, want):
    ok = closed_island(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("enclosed", [[1, 1, 1], [1, 0, 1], [1, 1, 1]], 1)
    test("edge", [[0, 1]], 0)
    test("open", [[1, 0], [1, 0]], 0)


main()


# follow-up:
# 1. area -> accumulate sizes of enclosed components
# 2. related problem -> graphs/must/number-of-islands.py
