# problem:
# LC 576 Out of Boundary Paths
# Count paths leaving a grid in at most max_move moves

# clarify:
# answer -> modulo 1000000007

# design:
# cells repeat, memo on (r, c, moves left)


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn*k), S: O(mn)
def find_paths(m, n, max_move, start_row, start_col):
    mod = 1_000_000_007
    memo = {}

    def dfs(r, c, left):
        if not (0 <= r < m and 0 <= c < n):
            return 1
        if left == 0:
            return 0
        if (r, c, left) in memo:
            return memo[(r, c, left)]
        total = 0
        for dr, dc in DIRS:
            total = (total + dfs(r + dr, c + dc, left - 1)) % mod
        memo[(r, c, left)] = total
        return total

    return dfs(start_row, start_col, max_move)


def test(label, m, n, max_move, start_row, start_col, want):
    ok = find_paths(m, n, max_move, start_row, start_col) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", 1, 1, 1, 0, 0, 4)
    test("no-moves", 1, 1, 0, 0, 0, 0)
    test("grid", 2, 2, 3, 0, 0, 14)


main()


# follow-up:
# 1. exact moves -> count escapes only on the final step
# 2. related problem -> dp/must/longest-increasing-path-matrix.py
