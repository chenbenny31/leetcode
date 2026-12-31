# problem:
# LC 694 Number of Distinct Islands
# Count distinct four-connected island shapes

# clarify:
# input -> integer cells, land is cleared during BFS
# translation -> equivalent, rotation -> distinct

# design:
# key = sorted offsets from the island's first cell


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# LC 694: islands equal up to a shift count once; key = sorted offsets of the cells
# from the island's first cell (the scan meets every island at its top-left-most cell)
# T: O(mn log(mn)), S: O(mn)
def num_distinct_islands(grid):
    m = len(grid)
    n = len(grid[0])
    # shapes = set of offset tuples, one per distinct shape
    shapes = set()
    for r in range(m):
        for c in range(n):
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            q = deque([(r, c)])
            cells = []
            while q:
                cr, cc = q.popleft()
                cells.append((cr - r, cc - c))
                for dr, dc in DIRS:
                    nr = cr + dr
                    nc = cc + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        q.append((nr, nc))
            shapes.add(tuple(sorted(cells)))
    return len(shapes)


def test(label, grid, want):
    ok = num_distinct_islands(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("same", [[1, 0, 1]], 1)
    test("empty", [[0]], 0)
    test("different", [[1, 1, 0, 1]], 2)


main()


# follow-up:
# 1. rotation allowed -> canonicalize transformed coordinates
# 2. related problem -> graphs/must/number-of-islands.py
