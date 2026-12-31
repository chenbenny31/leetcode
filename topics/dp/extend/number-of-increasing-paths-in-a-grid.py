# problem:
# LC 2328 Number of Increasing Paths in a Grid
# Count strictly increasing four-directional paths modulo 1000000007

# clarify:
# single cells -> count as paths

# design:
# memo holds cnts: 1 + cnts of the larger neighbors


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn), S: O(mn)
def count_increasing_paths(grid):
    mod = 1_000_000_007
    m = len(grid)
    n = len(grid[0])
    # memo[r][c] = num of increasing paths starting at (r, c)
    memo = [[0] * n for _ in range(m)]

    def dfs(r, c):
        if memo[r][c] != 0:
            return memo[r][c]
        total = 1
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > grid[r][c]:
                total = (total + dfs(nr, nc)) % mod
        memo[r][c] = total
        return total

    result = 0
    for r in range(m):
        for c in range(n):
            result = (result + dfs(r, c)) % mod
    return result


def test(label, grid, want):
    ok = count_increasing_paths(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("rising", [[1, 2]], 3)
    test("equal", [[1, 1]], 2)


main()


# follow-up:
# 1. longest path -> replace sum with max in the recurrence
# 2. related problem -> dp/must/longest-increasing-path-matrix.py
