"""
grid: 0 empty, 1 fresh, 2 rotten, every min each rotten rots adj 4
return the mins no fresh, -1 if never

clarify:
    no fresh at start -> return 0
    all fresh no rotten -> return -1
"""

from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# BFS with size per layer to simul one mine, count and check remain fresh
# T: O(mn), S: O(mn)
def oranges_rotting(grid):
    if not grid:
        return 0
    m = len(grid)
    n = len(grid[0])
    q = deque()
    fresh = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 2:
                q.append((r, c))  # enqueue rotten
            elif grid[r][c] == 1:
                fresh += 1

    minutes = 0
    while q and fresh > 0:
        for _ in range(len(q)): # per level
            cr, cc = q.popleft()
            for dr, dc in DIRS:
                nr = cr + dr
                nc = cc + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1

    if fresh > 0:
        return -1
    else:
        return minutes


def test(label, grid, want):
    copy = [row[:] for row in grid]
    ok = oranges_rotting(copy) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("nothing", [[0]], 0)
    test("all-rotten", [[2]], 0)
    test("no-rotten", [[1]], -1)
    test("one-step", [[2, 1]], 1)
    test("two-steps", [[2, 1, 1]], 2)
    test("two-sources", [[2, 1, 1, 2]], 1)
    test("blocked", [[2, 0, 1]], -1)
    test("diagonal-no", [[2, 0], [0, 1]], -1)


main()
