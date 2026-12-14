# LC 778 Swim in Rising Water (Hard) — Dijkstra on the max elevation of a path
# n x n grid of distinct elevations 0..n*n-1; at time t swim between 4-adjacent cells
# <= t; return the least t to get (0, 0) -> (n-1, n-1)
#
# clarify:
# start cell counts -> answer >= grid[0][0]
# swimming time -> 0
# 1 x 1 grid -> grid[0][0]
# ranges -> n <= 50

import heapq
from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# core idea: Dijkstra where the path cost = its highest cell; first pop of target = answer
# T: O(n^2 log n), S: O(n^2)
def swim_in_water(grid):
    n = len(grid)
    # seen[r][c] = cell already pushed
    seen = []
    for _ in range(n):
        seen.append([False] * n)
    # (max elevation on path, row, col), smallest first
    heap = [(grid[0][0], 0, 0)]
    seen[0][0] = True
    while heap:
        path_max, r, c = heapq.heappop(heap)
        if r == n - 1 and c == n - 1:
            return path_max
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= n or nc < 0 or nc >= n:
                continue
            if seen[nr][nc]:
                continue
            # mark on push: pops are non-decreasing, so a later push is never better
            seen[nr][nc] = True
            heapq.heappush(heap, (max(path_max, grid[nr][nc]), nr, nc))
    return -1


# corner to corner using only cells <= h
def reachable(grid, h):
    n = len(grid)
    if grid[0][0] > h:
        return False
    seen = {(0, 0)}
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if r == n - 1 and c == n - 1:
            return True
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= n or nc < 0 or nc >= n:
                continue
            if (nr, nc) not in seen and grid[nr][nc] <= h:
                seen.add((nr, nc))
                q.append((nr, nc))
    return False


# ==================== follow-up 1 ====================
# binary search the answer -> reachable at h stays so at h + 1; BFS over cells <= h

# T: O(n^2 log H), H = highest cell; S: O(n^2)
def swim_binary_search(grid):
    highest = 0
    for row in grid:
        for val in row:
            highest = max(highest, val)
    lo = 0
    hi = highest + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if not reachable(grid, mid):
            lo = mid + 1
        else:
            hi = mid
    return lo


# ==================== follow-up 2 ====================
# union-find by time -> open cells in elevation order, union; stop at corner connect

def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def unite(parent, size, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)
    if root_a == root_b:
        return False
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True


# T: O(n^2 log n), S: O(n^2)
def swim_union_find(grid):
    n = len(grid)
    # (elevation, row, col), lowest first
    cells = []
    for r in range(n):
        for c in range(n):
            cells.append((grid[r][c], r, c))
    cells.sort()
    parent = []
    for cell in range(n * n):
        parent.append(cell)
    size = [1] * (n * n)
    is_open = [False] * (n * n)
    for height, r, c in cells:
        is_open[r * n + c] = True
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < n and 0 <= nc < n and is_open[nr * n + nc]:
                unite(parent, size, r * n + c, nr * n + nc)
        if is_open[0] and is_open[n * n - 1]:
            if find(parent, 0) == find(parent, n * n - 1):
                return height
    return -1


# ==================== follow-up 3 ====================
# min effort path (LC 1631) -> cost on edges |diff|: effort[r][c], relax, skip stale

# T: O(m * n log(m * n)), S: O(m * n)
def minimum_effort_path(heights):
    m = len(heights)
    n = len(heights[0])
    effort = []
    for _ in range(m):
        effort.append([float("inf")] * n)
    effort[0][0] = 0
    heap = [(0, 0, 0)]
    while heap:
        cur, r, c = heapq.heappop(heap)
        if r == m - 1 and c == n - 1:
            return cur
        if cur > effort[r][c]:
            continue
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            nxt = max(cur, abs(heights[nr][nc] - heights[r][c]))
            if nxt < effort[nr][nc]:
                effort[nr][nc] = nxt
                heapq.heappush(heap, (nxt, nr, nc))
    return -1


# ==================== follow-up 4 ====================
# max-min path (LC 1102) -> mirror: max-heap on the path min

# T: O(m * n log(m * n)), S: O(m * n)
def maximum_minimum_path(grid):
    m = len(grid)
    n = len(grid[0])
    seen = {(0, 0)}
    # (-path min, row, col): the largest path min on top
    heap = [(-grid[0][0], 0, 0)]
    while heap:
        neg, r, c = heapq.heappop(heap)
        if r == m - 1 and c == n - 1:
            return -neg
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n or (nr, nc) in seen:
                continue
            seen.add((nr, nc))
            heapq.heappush(heap, (-min(-neg, grid[nr][nc]), nr, nc))
    return -1


# ==================== tests ====================


def test(label, grid, want):
    ok = swim_in_water(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", [[0]], 0)
    test("down-then-right", [[0, 3], [1, 2]], 2)
    test("must-climb", [[0, 5, 1], [6, 7, 2], [8, 4, 3]], 5)
    test("height-gaps", [[10, 50], [20, 30]], 30)


main()

# follow-up:
# 1. binary search the answer -> reachable at h stays so at h + 1; BFS over cells <= h
# 2. union-find by time -> open cells in elevation order, union; stop at corner connect
# 3. min effort path (LC 1631) -> cost on edges |diff|: effort[r][c], relax, skip stale
# 4. max-min path (LC 1102) -> mirror: max-heap on the path min
