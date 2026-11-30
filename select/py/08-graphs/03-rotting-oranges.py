# LC 994 Rotting Oranges (Medium) — multi-source BFS by layers
# grid: 0 empty, 1 fresh, 2 rotten. Every minute each rotten orange rots its 4
# neighbors. Return the minutes until no fresh orange is left, or -1 if one never rots
#
# clarify:
# no fresh orange at the start -> 0
# fresh oranges but no rotten one -> -1
# diagonal -> not a neighbor

from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# core idea: queue every rotten orange at once; each BFS layer is one minute; count the
# fresh ones down and check none is left
# T: O(R * C), S: O(R * C)
def oranges_rotting(grid):
    rows = len(grid)
    cols = len(grid[0])
    q = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    minutes = 0
    while q and fresh > 0:
        for _ in range(len(q)):
            cr, cc = q.popleft()
            for dr, dc in DIRS:
                nr = cr + dr
                nc = cc + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1
    if fresh > 0:
        return -1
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

# follow-up:
# 1. each orange's rot time -> a dist grid instead of the minute counter
# 2. walls and gates (LC 286) -> the same multi-source BFS from every gate
# 3. shortest bridge (LC 934) -> BFS from all cells of one island at once
