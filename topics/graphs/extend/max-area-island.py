# problem:
# LC 695 Max Area of Island (Medium)
# largest area of a 4-directionally connected island of 1s, or 0 if there is none

# clarify:
# connectivity -> 4 directions
# no land -> 0
# input -> modified, counted land is set to 0

# design:
# BFS flood fill
# count the cells in each BFS, keep the max


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# LC 695: the same BFS, counting each island's cells; LC 695 uses ints 1 / 0
# T: O(R*C), S: O(R*C)
def max_area_of_island(grid):
    m = len(grid)
    n = len(grid[0])
    best = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            q = deque([(r, c)])
            area = 0
            while q:
                cr, cc = q.popleft()
                area += 1
                for dr, dc in DIRS:
                    nr = cr + dr
                    nc = cc + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        q.append((nr, nc))
            best = max(best, area)
    return best


def test(label, grid, want):
    got = max_area_of_island(grid)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-islands", [[1, 1, 0, 1], [0, 1, 0, 0], [0, 0, 0, 1]], 3)
    test("diagonal-apart", [[1, 0], [0, 1]], 1)
    test("all-water", [[0, 0]], 0)
    test("all-land", [[1, 1], [1, 1]], 4)


main()


# follow-up:
# 1. online updates -> union neighboring components and maintain max size
# 2. related problem -> graphs/must/number-of-islands.py
