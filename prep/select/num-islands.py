"""
grid, "1" for land, "0" for water, island is 4-dir connected lands
return the count of islands

clarify:
    grid only contains "1" and "0"
    4-dir
    allow in-place change of grid
    empty grid -> return 0
"""

from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# scan grid, unvisited land trigger a BFS, sink connected lands,
# T: O(mn), S: O(mn)
def num_islands(grid):
    if not grid:
        return 0
    m = len(grid)
    n = len(grid[0])
    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] != '1':
                continue
            count += 1
            grid[r][c] = "2"
            q = deque()
            q.append((r, c))
            while q:
                cr, cc = q.popleft()
                for dr, dc in DIRS:
                    nr = cr + dr
                    nc = cc + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
                        grid[nr][nc] = "2"
                        q.append((nr, nc))
    return count

def test(label, grid, want):
    copy = [row[:] for row in grid]
    ok = num_islands(copy) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 0)
    test("water", [["0"]], 0)
    test("one-cell", [["1"]], 1)
    test("connected", [["1", "1"]], 1)
    test("two", [["1", "0", "1"]], 2)
    test("diagonal-not-connected", [["1", "0"], ["0", "1"]], 2)
    test("u-shape", [["1", "0", "1"], ["1", "1", "1"]], 1)


main()
