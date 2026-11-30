# LC 200 Number of Islands (Medium) — grid BFS flood fill
# grid of "1" (land) and "0" (water); an island is a group of 4-connected land cells.
# Count the islands
#
# clarify:
# cells -> the strs "1" and "0" (LC)
# diagonal -> not connected
# may change the grid -> yes, visited land becomes "0" (else a seen set)
# empty grid -> 0

from collections import deque

# up, down, left, right
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# core idea: scan the cells; each unvisited land cell starts a BFS that sinks its whole
# island, so each island is counted once
# T: O(R * C), S: O(R * C) for the queue in the worst case
def num_islands(grid):
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1":
                continue
            count += 1
            # a cell is sunk when it is queued, so it is queued once
            grid[r][c] = "0"
            q = deque([(r, c)])
            while q:
                cr, cc = q.popleft()
                for dr, dc in DIRS:
                    nr = cr + dr
                    nc = cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"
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

# follow-up:
# 1. max area (LC 695) -> count the cells in each BFS, keep the max
# 2. union-find -> union each land cell with its right and down land; count the roots
# 3. distinct shapes (LC 694) -> key = sorted offsets from the island's first cell
# 4. grid must stay unchanged -> a seen set of (r, c)
