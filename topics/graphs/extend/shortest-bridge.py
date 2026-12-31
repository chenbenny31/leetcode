# problem:
# LC 934 Shortest Bridge
# Flip fewest water cells to connect two islands

# clarify:
# connectivity -> four directions

# design:
# BFS from all cells of one island at once


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# (r, c) of the first land cell in scan order
def first_land(grid):
    m = len(grid)
    n = len(grid[0])
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1:
                return (r, c)
    return None


# LC 934: grid of 1 / 0 with exactly two islands; fewest 0s to flip so they join.
# Mark one island as 2 and queue all of its cells, then BFS over the water by layers;
# the first layer that touches a 1 is the answer
# T: O(mn), S: O(mn)
def shortest_bridge(grid):
    m = len(grid)
    n = len(grid[0])
    # q = every cell of the first island: the start layer of the BFS
    q = deque()
    start = first_land(grid)
    grid[start[0]][start[1]] = 2
    stack = [start]
    while stack:
        cr, cc = stack.pop()
        q.append((cr, cc))
        for dr, dc in DIRS:
            nr = cr + dr
            nc = cc + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                stack.append((nr, nc))

    flips = 0
    while q:
        for _ in range(len(q)):
            cr, cc = q.popleft()
            for dr, dc in DIRS:
                nr = cr + dr
                nc = cc + dc
                if not (0 <= nr < m and 0 <= nc < n):
                    continue
                if grid[nr][nc] == 1:
                    return flips
                if grid[nr][nc] == 0:
                    grid[nr][nc] = 2
                    q.append((nr, nc))
        flips += 1
    return -1


def test(label, grid, want):
    ok = shortest_bridge(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [[1, 0, 1]], 1)
    test("two", [[1, 0, 0, 1]], 2)
    test("wide", [[1, 1, 0, 1]], 1)


main()


# follow-up:
# 1. many islands -> multi-source BFS with component labels
# 2. related problem -> graphs/must/rotting-oranges.py
