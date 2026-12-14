# 10 · Number of Islands (Cisco graduate 2025, Medium) — LC 200
# Count 4-connected groups of "1" cells in a rectangular grid of "1" and "0".
#
# clarify:
# diagonals do not connect; cells are strings
# empty grid -> 0
# caller keeps its grid -> flood fill a copy

from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# BFS adapted from select/py/must/08-graphs/01-number-of-islands.py.
# core idea: each unvisited land cell starts a BFS that sinks its entire island
# T: O(rows * cols), S: O(rows * cols)
def num_islands(grid):
    if not grid:
        return 0
    grid = [row[:] for row in grid]
    rows = len(grid)
    cols = len(grid[0])
    islands = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "1":
                continue
            islands += 1
            # Mark when queued so each land cell is expanded once.
            grid[row][col] = "0"
            queue = deque([(row, col)])
            while queue:
                cur_row, cur_col = queue.popleft()
                for row_step, col_step in DIRS:
                    next_row = cur_row + row_step
                    next_col = cur_col + col_step
                    if not (0 <= next_row < rows and 0 <= next_col < cols):
                        continue
                    if grid[next_row][next_col] == "1":
                        grid[next_row][next_col] = "0"
                        queue.append((next_row, next_col))
    return islands


# Union-find alternative. Count land cells and subtract each successful union.
# T: O(rows * cols * α(rows * cols)), S: O(rows * cols)
def num_islands_union_find(grid):
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    # parent[cell] links to its component; size[root] counts cells in the component.
    parent = list(range(rows * cols))
    size = [1] * (rows * cols)

    def find(cell):
        while parent[cell] != cell:
            parent[cell] = parent[parent[cell]]
            cell = parent[cell]
        return cell

    def unite(first, second):
        first_root = find(first)
        second_root = find(second)
        if first_root == second_root:
            return False
        if size[first_root] < size[second_root]:
            first_root, second_root = second_root, first_root
        parent[second_root] = first_root
        size[first_root] += size[second_root]
        return True

    islands = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "1":
                continue
            islands += 1
            cell = row * cols + col
            if col + 1 < cols and grid[row][col + 1] == "1":
                if unite(cell, cell + 1):
                    islands -= 1
            if row + 1 < rows and grid[row + 1][col] == "1":
                if unite(cell, cell + cols):
                    islands -= 1
    return islands


def test(label, grid, want):
    original = [row[:] for row in grid]
    got = num_islands(grid)
    print(label, "PASS" if got == want and grid == original else "FAIL")


def main():
    test("empty", [], 0)
    test("water", [["0"]], 0)
    test("one-cell", [["1"]], 1)
    test("connected", [["1", "1"]], 1)
    test("diagonal", [["1", "0"], ["0", "1"]], 2)
    test("u-shape", [["1", "0", "1"], ["1", "1", "1"]], 1)


main()

# follow-up:
# 1. land added online (LC 305) -> +1 per new land, -1 per successful union
# 2. max area (LC 695) -> count cells in each flood fill
# 3. enclosed regions (LC 1254) -> flood from the boundary first
# 4. battleships (LC 419) -> count cells with no ship neighbor above or to the left
# 5. diagonal connectivity -> include all eight directions
# 6. distinct shapes (LC 694) -> key = sorted offsets from the first cell of each island
# 7. surrounded regions (LC 130) -> mark the boundary-connected O cells before flipping
# 8. Pacific Atlantic (LC 417) -> flood uphill from both ocean boundaries and intersect
