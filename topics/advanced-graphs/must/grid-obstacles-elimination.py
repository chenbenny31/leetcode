# problem:
# LC 1293 Shortest Path in a Grid with Obstacles Elimination (Hard)
# m x n grid, 0 empty, 1 obstacle; walk 4-dir (0, 0) -> (m-1, n-1), removing <= k
# obstacles; return the fewest steps, or -1 if impossible

# clarify:
# start / target cells -> empty
# k = 0 -> plain BFS
# 1 x 1 grid -> 0
# ranges -> m, n <= 40, k <= m * n

# design:
# BFS on states
# BFS over (row, col, removals left); same cell, other left = other state


import heapq
from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(m * n * k), S: O(m * n * k)
def shortest_path(grid, k):
    m = len(grid)
    n = len(grid[0])
    # dist[r][c][left] = steps to (r, c) with `left` removals unused, -1 = unseen
    dist = []
    for r in range(m):
        row = []
        for c in range(n):
            row.append([-1] * (k + 1))
        dist.append(row)
    dist[0][0][k] = 0
    # states in non-decreasing steps
    q = deque([(0, 0, k)])
    while q:
        r, c, left = q.popleft()
        if r == m - 1 and c == n - 1:
            return dist[r][c][left]
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            # stepping onto an obstacle uses one removal
            nxt_left = left - grid[nr][nc]
            if nxt_left < 0 or dist[nr][nc][nxt_left] != -1:
                continue
            dist[nr][nc][nxt_left] = dist[r][c][left] + 1
            q.append((nr, nc, nxt_left))
    return -1


def test(label, grid, k, want):
    ok = shortest_path(grid, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    wall = [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
    test("break-wall", wall, 1, 4)
    test("walled-off", wall, 0, -1)
    test("not-enough", [[0, 1, 1], [1, 1, 0]], 1, -1)
    test("single", [[0]], 0, 0)


main()


# ==================== follow-up 1 ====================
# prune large k -> k >= m + n - 2: a Manhattan path clears all on it, return m + n - 2

def shortest_path_pruned(grid, k):
    m = len(grid)
    n = len(grid[0])
    if k >= m + n - 2:
        return m + n - 2

    # dist[r][c][left] = steps to (r, c) with `left` removals unused, -1 = unseen
    dist = []
    for r in range(m):
        row = []
        for c in range(n):
            row.append([-1] * (k + 1))
        dist.append(row)
    dist[0][0][k] = 0
    # states in non-decreasing steps
    q = deque([(0, 0, k)])
    while q:
        r, c, left = q.popleft()
        if r == m - 1 and c == n - 1:
            return dist[r][c][left]
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            # stepping onto an obstacle uses one removal
            nxt_left = left - grid[nr][nc]
            if nxt_left < 0 or dist[nr][nc][nxt_left] != -1:
                continue
            dist[nr][nc][nxt_left] = dist[r][c][left] + 1
            q.append((nr, nc, nxt_left))
    return -1


# ==================== follow-up 2 ====================
# less memory -> best[r][c] = most removals left seen; skip a state with no more left

# T: O(m * n * k), S: O(m * n) besides the queue
def shortest_path_best_left(grid, k):
    m = len(grid)
    n = len(grid[0])
    best = []
    for _ in range(m):
        best.append([-1] * n)
    best[0][0] = k
    # (row, col, removals left), one BFS layer per step
    q = deque([(0, 0, k)])
    steps = 0
    while q:
        for _ in range(len(q)):
            r, c, left = q.popleft()
            if r == m - 1 and c == n - 1:
                return steps
            for dr, dc in DIRS:
                nr = r + dr
                nc = c + dc
                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue
                nxt_left = left - grid[nr][nc]
                # an earlier visit with as many removals is at least as good
                if nxt_left <= best[nr][nc]:
                    continue
                best[nr][nc] = nxt_left
                q.append((nr, nc, nxt_left))
        steps += 1
    return -1


# ==================== follow-up 3 ====================
# weighted cells -> Dijkstra on the same (r, c, left) state

# cost[r][c] >= 0 to enter a cell; cheapest total, or -1
# T: O(m * n * k log(m * n * k)), S: O(m * n * k)
def cheapest_path(grid, cost, k):
    m = len(grid)
    n = len(grid[0])
    # dist[(r, c, left)] = cheapest cost found
    dist = {(0, 0, k): 0}
    heap = [(0, 0, 0, k)]
    while heap:
        total, r, c, left = heapq.heappop(heap)
        if r == m - 1 and c == n - 1:
            return total
        if total > dist[(r, c, left)]:
            continue
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            nxt_left = left - grid[nr][nc]
            if nxt_left < 0:
                continue
            state = (nr, nc, nxt_left)
            nxt_total = total + cost[nr][nc]
            if state not in dist or nxt_total < dist[state]:
                dist[state] = nxt_total
                heapq.heappush(heap, (nxt_total, nr, nc, nxt_left))
    return -1


# ==================== follow-up 4 ====================
# standalone: advanced-graphs/extend/minimum-obstacle-removal-to-reach-corner.py
# fewest obstacles removed (LC 2290) -> 0-1 BFS on cells, cost 1 to enter an obstacle

# T: O(m * n), S: O(m * n)
def minimum_obstacles(grid):
    m = len(grid)
    n = len(grid[0])
    dist = []
    for _ in range(m):
        dist.append([float("inf")] * n)
    dist[0][0] = 0
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            total = dist[r][c] + grid[nr][nc]
            if total < dist[nr][nc]:
                dist[nr][nc] = total
                if grid[nr][nc] == 0:
                    q.appendleft((nr, nc))
                else:
                    q.append((nr, nc))
    return dist[m - 1][n - 1]


# follow-up:
# 5. fuel and chargers -> Dijkstra on (r, c, fuel), pay entry cost and refill on arrival
