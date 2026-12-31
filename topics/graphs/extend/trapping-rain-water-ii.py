# problem:
# LC 407 Trapping Rain Water II
# Compute water trapped on a rectangular height map

# clarify:
# escape -> through any boundary cell

# design:
# min-heap of boundary cells, flood inward


import heapq


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# the lowest wall on the frontier fixes the water level of its neighbors
# T: O(mn*log(mn)), S: O(mn)
def trap_2d(grid):
    m = len(grid)
    n = len(grid[0])
    visited = []
    for _ in range(m):
        visited.append([False] * n)
    # (wall level, r, c)
    heap = []
    for r in range(m):
        for c in range(n):
            if r == 0 or r == m - 1 or c == 0 or c == n - 1:
                heapq.heappush(heap, (grid[r][c], r, c))
                visited[r][c] = True

    water = 0
    while heap:
        level, r, c = heapq.heappop(heap)
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < m and 0 <= nc < n) or visited[nr][nc]:
                continue
            visited[nr][nc] = True
            water += max(0, level - grid[nr][nc])
            heapq.heappush(heap, (max(level, grid[nr][nc]), nr, nc))
    return water


def test(label, grid, want):
    ok = trap_2d(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    grid = [[3, 3, 3], [3, 1, 3], [3, 3, 3]]
    test("basin", grid, 2)
    test("small", [[1, 2], [2, 1]], 0)


main()


# follow-up:
# 1. water map -> save final boundary level per cell
# 2. related problem -> two-pointers/must/trapping-rain-water.py
