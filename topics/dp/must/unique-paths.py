# problem:
# LC 62 Unique Paths (Medium)
# cnt paths from top-left to bottom-right of an m x n grid; moves = right or down

# clarify:
# allowed moves -> right / down only
# grid size, cnt fits in int? -> C++: use long long
# obstacles -> none; else follow-up (LC 63)
# 1 x 1 grid -> 1 path

# design:
# grid DP
# paths to a cell = paths from above + paths from the left; one rolling row


# T: O(m * n), S: O(n)
def unique_paths(m, n):
    # dp[col] = paths to (row, col); the first row and first column are all 1
    dp = [1] * n
    for row in range(1, m):
        for col in range(1, n):
            # old dp[col] = cell above, dp[col - 1] = cell on the left
            dp[col] += dp[col - 1]
    return dp[n - 1]


def test(label, m, n, want):
    ok = unique_paths(m, n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single-cell", 1, 1, 1)
    test("single-row", 1, 5, 1)
    test("two-by-two", 2, 2, 2)
    test("three-by-four", 3, 4, 10)


main()


# ==================== follow-up 1 ====================
# standalone: dp/extend/unique-paths-ii.py
# obstacles (LC 63) -> dp = 0 on a blocked cell (first row / column stop at a block)

# grid[row][col] = 1 means blocked. T: O(m * n), S: O(n)
def unique_paths_obstacles(grid):
    m = len(grid)
    n = len(grid[0])
    dp = [0] * n
    dp[0] = 1
    for row in range(m):
        for col in range(n):
            if grid[row][col] == 1:
                dp[col] = 0
            elif col > 0:
                dp[col] += dp[col - 1]
    return dp[n - 1]


# ==================== follow-up 2 ====================
# standalone: dp/extend/min-path-sum.py
# min path sum (LC 64) -> dp = cell + min(top, left)

# T: O(m * n), S: O(n)
def min_path_sum(grid):
    m = len(grid)
    n = len(grid[0])
    # dp[col] = cheapest path to (row, col); inf = no row above yet
    dp = [float("inf")] * n
    dp[0] = 0
    for row in range(m):
        dp[0] += grid[row][0]
        for col in range(1, n):
            dp[col] = grid[row][col] + min(dp[col], dp[col - 1])
    return dp[n - 1]


# ==================== follow-up 3 ====================
# one column right, row -1 / 0 / +1 (Google) -> column by column, fresh array

# bottom-left to bottom-right
def column_paths(m, n):
    # ways[row] = paths to (row, cur column)
    ways = [0] * m
    ways[m - 1] = 1
    for _ in range(1, n):
        nxt = [0] * m
        for row in range(m):
            for prev in range(row - 1, row + 2):
                if 0 <= prev < m:
                    nxt[row] += ways[prev]
        ways = nxt
    return ways[m - 1]


# ==================== follow-up 4 ====================
# checkpoints in order (columns must rise) -> multiply the cnts of the segments

# ways to go from start_row to end_row in exactly steps columns. T: O(m * steps)
def segment_paths(m, start_row, end_row, steps):
    # ways[row] = paths to (row, cur column)
    ways = [0] * m
    ways[start_row] = 1
    for _ in range(steps):
        nxt = [0] * m
        for row in range(m):
            for prev in range(row - 1, row + 2):
                if 0 <= prev < m:
                    nxt[row] += ways[prev]
        ways = nxt
    return ways[end_row]


# checkpoints = (row, col) in visiting order, moves of follow-up 3. T: O(m * n)
def checkpoint_paths(m, n, checkpoints):
    stops = []
    for point in checkpoints:
        stops.append(point)
    stops.append((m - 1, n - 1))
    total = 1
    cur_row = m - 1
    cur_col = 0
    for row, col in stops:
        if col < cur_col:
            return 0
        # 0 steps gives 1 on the same cell and 0 on another row of the same column
        total *= segment_paths(m, cur_row, row, col - cur_col)
        cur_row = row
        cur_col = col
    return total


# ==================== follow-up 5 ====================
# standalone: dp/extend/maximal-square.py
# maximal square (LC 221) -> dp = 1 + min(top, left, top-left) on a '1' cell

# area of the biggest all-'1' square. T: O(m * n), S: O(n)
def maximal_square(matrix):
    m = len(matrix)
    n = len(matrix[0])
    # side[col + 1] = side of the biggest square ending at (row, col)
    side = [0] * (n + 1)
    best = 0
    for row in range(m):
        # top-left value, saved before it is overwritten
        diag = 0
        for col in range(1, n + 1):
            top = side[col]
            if matrix[row][col - 1] == "1":
                side[col] = 1 + min(top, side[col - 1], diag)
                best = max(best, side[col])
            else:
                side[col] = 0
            diag = top
    return best * best


# ==================== follow-up 6 ====================
# closed form -> C(m + n - 2, m - 1); multiply and divide step by step

# T: O(min(m, n)), S: O(1)
def unique_paths_formula(m, n):
    total = m + n - 2
    k = min(m, n) - 1
    res = 1
    for i in range(1, k + 1):
        # res is C(total - k + i, i) after this line, so the division is exact
        res = res * (total - k + i) // i
    return res

# follow-up:
# 7. dungeon game (LC 174) -> dp from the end: need = max(1, min(right, down) - cell)
