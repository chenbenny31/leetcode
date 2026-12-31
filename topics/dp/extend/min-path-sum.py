# problem:
# LC 64 Minimum Path Sum (Medium)
# smallest sum of a top-left to bottom-right path moving right or down in a grid of
# non-negative numbers

# clarify:
# start and end cells -> both counted
# empty grid -> not expected (LC: m, n >= 1)
# input grid -> unchanged

# design:
# rolling 1D DP
# dp = cell + min(top, left)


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


def test(label, grid, want):
    got = min_path_sum(grid)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", [[5]], 5)
    test("row", [[1, 2, 3]], 6)
    test("detour", [[1, 9, 1], [1, 9, 1], [1, 1, 1]], 5)
    test("square", [[1, 2], [1, 1]], 3)


main()


# follow-up:
# 1. reconstruct route -> retain the predecessor for each cell
# 2. related problem -> dp/must/unique-paths.py
