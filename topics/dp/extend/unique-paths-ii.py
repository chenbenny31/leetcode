# problem:
# LC 63 Unique Paths II (Medium)
# count right / down paths from the top-left to the bottom-right of a grid where cells
# marked 1 are obstacles

# clarify:
# start or end blocked -> 0
# empty grid -> not expected (LC: m, n >= 1)
# input grid -> unchanged

# design:
# rolling 1D DP
# dp = 0 on a blocked cell (first row / column stop at a block)


# grid[row][col] = 1 means blocked
# T: O(m * n), S: O(n)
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


def test(label, grid, want):
    got = unique_paths_obstacles(grid)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("open", [[0, 0], [0, 0]], 2)
    test("centre-block", [[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2)
    test("start-blocked", [[1, 0], [0, 0]], 0)
    test("end-blocked", [[0, 0], [0, 1]], 0)


main()


# follow-up:
# 1. remove one obstacle -> add a used-removal state
# 2. related problem -> dp/must/unique-paths.py
