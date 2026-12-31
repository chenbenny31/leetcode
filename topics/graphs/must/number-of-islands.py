# problem:
# LC 200 Number of Islands (Medium)
# grid of "1" (land) and "0" (water); an island is a group of 4-connected land cells.
# Count the islands

# clarify:
# cells -> the strs "1" and "0" (LC)
# diagonal -> not connected
# may change the grid -> yes, visited land becomes "0" (else a seen set)
# empty grid -> 0

# design:
# grid BFS flood fill
# Start a BFS at each remaining land cell and mark its entire island as water.


from collections import deque

# up, down, left, right
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(R * C), S: O(R * C) for the queue in the worst case
def num_islands(grid):
    if not grid:
        return 0
    m = len(grid)
    n = len(grid[0])
    count = 0
    for r in range(m):
        for c in range(n):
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
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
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


# ==================== follow-up 1 ====================
# standalone: graphs/extend/max-area-island.py
# max area (LC 695) -> count the cells in each BFS, keep the max

# LC 695: the same BFS, counting each island's cells; LC 695 uses ints 1 / 0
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


# ==================== follow-up 2 ====================
# union-find -> union each land cell with its right and down land; count the roots

# root of x's set, with path halving
def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


# joins the sets of a and b, smaller under larger; False if already one set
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


# cell (r, c) is set r * n + c; islands = land cells - successful unions
# T: O(R * C * alpha), S: O(R * C); the grid is not changed
def num_islands_uf(grid):
    if not grid:
        return 0
    m = len(grid)
    n = len(grid[0])
    parent = list(range(m * n))
    size = [1] * (m * n)
    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] != "1":
                continue
            count += 1
            # right and down only: each pair of neighbors is joined once
            for dr, dc in ((0, 1), (1, 0)):
                nr = r + dr
                nc = c + dc
                if nr < m and nc < n and grid[nr][nc] == "1":
                    if unite(parent, size, r * n + c, nr * n + nc):
                        count -= 1
    return count


# ==================== follow-up 3 ====================
# standalone: graphs/extend/number-of-distinct-islands.py
# distinct shapes (LC 694) -> key = sorted offsets from the island's first cell

# LC 694: islands equal up to a shift count once; key = sorted offsets of the cells
# from the island's first cell (the scan meets every island at its top-left-most cell)
# T: O(R * C * log), S: O(R * C)
def num_distinct_islands(grid):
    m = len(grid)
    n = len(grid[0])
    # shapes = set of offset tuples, one per distinct shape
    shapes = set()
    for r in range(m):
        for c in range(n):
            if grid[r][c] != "1":
                continue
            grid[r][c] = "0"
            q = deque([(r, c)])
            cells = []
            while q:
                cr, cc = q.popleft()
                cells.append((cr - r, cc - c))
                for dr, dc in DIRS:
                    nr = cr + dr
                    nc = cc + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"
                        q.append((nr, nc))
            shapes.add(tuple(sorted(cells)))
    return len(shapes)


# ==================== follow-up 5 ====================
# standalone: graphs/extend/number-of-islands-ii.py
# land added cell by cell (LC 305) -> union-find: +1 per new land, -1 per union

# LC 305: the grid starts as water; the num of islands after each added cell
# T: O(R * C + k * alpha), S: O(R * C)
def num_islands_added(m, n, positions):
    parent = list(range(m * n))
    size = [1] * (m * n)
    land = [False] * (m * n)
    count = 0
    out = []
    for r, c in positions:
        cell = r * n + c
        # the same cell added twice changes nothing
        if not land[cell]:
            land[cell] = True
            count += 1
            for dr, dc in DIRS:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < m and 0 <= nc < n and land[nr * n + nc]:
                    if unite(parent, size, cell, nr * n + nc):
                        count -= 1
        out.append(count)
    return out


# ==================== follow-up 6 ====================
# standalone: graphs/extend/pacific-atlantic.py
# Pacific Atlantic (LC 417) -> flood uphill from each ocean's edge; keep both

# the cells reached by walking uphill (or level) from the start cells
def flood_uphill(heights, starts):
    m = len(heights)
    n = len(heights[0])
    seen = set(starts)
    q = deque(starts)
    while q:
        cr, cc = q.popleft()
        for dr, dc in DIRS:
            nr = cr + dr
            nc = cc + dc
            if not (0 <= nr < m and 0 <= nc < n):
                continue
            if (nr, nc) not in seen and heights[nr][nc] >= heights[cr][cc]:
                seen.add((nr, nc))
                q.append((nr, nc))
    return seen


# LC 417: cells whose water reaches both oceans; Pacific = top and left edges,
# Atlantic = bottom and right edges. T: O(R * C), S: O(R * C)
def pacific_atlantic(heights):
    m = len(heights)
    n = len(heights[0])
    pacific = []
    atlantic = []
    for r in range(m):
        pacific.append((r, 0))
        atlantic.append((r, n - 1))
    for c in range(n):
        pacific.append((0, c))
        atlantic.append((m - 1, c))
    from_pacific = flood_uphill(heights, pacific)
    from_atlantic = flood_uphill(heights, atlantic)
    out = []
    for r in range(m):
        for c in range(n):
            if (r, c) in from_pacific and (r, c) in from_atlantic:
                out.append([r, c])
    return out


# follow-up:
# 4. grid must stay unchanged -> a seen set of (r, c)
# 7. surrounded regions (LC 130) -> mark the edge 'O's safe, flip the other 'O's
