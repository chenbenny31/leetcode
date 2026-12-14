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


# ==================== follow-up 2 ====================
# walls and gates (LC 286) -> the same multi-source BFS from every gate

# LC 286: -1 wall, 0 gate, 2^31 - 1 empty room; fill every room with its distance to
# the nearest gate, in place. BFS from all gates at once: a room's first visit is
# from its nearest gate. T: O(R * C), S: O(R * C)
def walls_and_gates(rooms):
    if not rooms:
        return
    empty = 2 ** 31 - 1
    rows = len(rooms)
    cols = len(rooms[0])
    q = deque()
    for r in range(rows):
        for c in range(cols):
            if rooms[r][c] == 0:
                q.append((r, c))
    while q:
        cr, cc = q.popleft()
        for dr, dc in DIRS:
            nr = cr + dr
            nc = cc + dc
            if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == empty:
                rooms[nr][nc] = rooms[cr][cc] + 1
                q.append((nr, nc))


# ==================== follow-up 3 ====================
# shortest bridge (LC 934) -> BFS from all cells of one island at once

# (r, c) of the first land cell in scan order
def first_land(grid):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1:
                return (r, c)
    return None


# LC 934: grid of 1 / 0 with exactly two islands; fewest 0s to flip so they join.
# Mark one island as 2 and queue all of its cells, then BFS over the water by layers;
# the first layer that touches a 1 is the answer. T: O(R * C), S: O(R * C)
def shortest_bridge(grid):
    rows = len(grid)
    cols = len(grid[0])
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
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                stack.append((nr, nc))

    flips = 0
    while q:
        for _ in range(len(q)):
            cr, cc = q.popleft()
            for dr, dc in DIRS:
                nr = cr + dr
                nc = cc + dc
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                if grid[nr][nc] == 1:
                    return flips
                if grid[nr][nc] == 0:
                    grid[nr][nc] = 2
                    q.append((nr, nc))
        flips += 1
    return -1


# ==================== tests ====================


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
# 4. dist to the nearest 0 (LC 542) -> BFS from every 0, dist set on push
# 5. per-cell rot delays -> multi-source Dijkstra on the time
