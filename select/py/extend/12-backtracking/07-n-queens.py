# LC 51 N-Queens (Hard) — row-by-row backtracking with column / diagonal flags
# return all ways to place n queens on an n x n board so that no two attack each other
# ('Q' = queen, '.' = empty)
#
# clarify:
# attack -> same row, column or diagonal
# board -> list of n strs, one per row
# order of solutions -> any
# no solution (n = 2, 3) -> []


# core idea: one queen per row; O(1) conflict checks via flags
# T: O(n!), S: O(n^2) besides the output
def solve_n_queens(n):
    # cur partial placement
    board = []
    for _ in range(n):
        board.append(["."] * n)
    # cols[c] = column c taken
    cols = [False] * n
    # diag[r + c] = '/' diagonal taken
    diag = [False] * (2 * n - 1)
    # anti[r - c + n - 1] = '\' diagonal taken (shifted to be non-negative)
    anti = [False] * (2 * n - 1)
    result = []

    # places a queen in row r, then recurses on row r + 1
    def dfs(r):
        if r == n:
            rows = []
            for row in board:
                rows.append("".join(row))
            result.append(rows)
            return
        for c in range(n):
            diag_id = r + c
            anti_id = r - c + n - 1
            if cols[c] or diag[diag_id] or anti[anti_id]:
                continue
            cols[c] = True
            diag[diag_id] = True
            anti[anti_id] = True
            board[r][c] = "Q"
            dfs(r + 1)
            board[r][c] = "."
            cols[c] = False
            diag[diag_id] = False
            anti[anti_id] = False

    dfs(0)
    return result


# ==================== follow-up 1 ====================
# count only (LC 52) -> same dfs without the board, return the sum


# T: O(n!), S: O(n)
def total_n_queens(n):
    cols = [False] * n
    diag = [False] * (2 * n - 1)
    anti = [False] * (2 * n - 1)

    def dfs(r):
        if r == n:
            return 1
        total = 0
        for c in range(n):
            if cols[c] or diag[r + c] or anti[r - c + n - 1]:
                continue
            cols[c] = True
            diag[r + c] = True
            anti[r - c + n - 1] = True
            total += dfs(r + 1)
            cols[c] = False
            diag[r + c] = False
            anti[r - c + n - 1] = False
        return total

    return dfs(0)


# ==================== follow-up 2 ====================
# bitmask flags -> avail = free columns of the row, take the lowest bit p each time


# T: O(n!), S: O(n) stack
def total_n_queens_bits(n):
    full = (1 << n) - 1

    # cols / d / a = columns of the next row attacked by column and by each diagonal
    def dfs(cols, d, a):
        if cols == full:
            return 1
        total = 0
        avail = full & ~(cols | d | a)
        while avail:
            p = avail & -avail
            avail -= p
            total += dfs(cols | p, (d | p) << 1, (a | p) >> 1)
        return total

    return dfs(0, 0, 0)


# ==================== tests ====================


def test(label, n, want_count, want_first):
    got = solve_n_queens(n)
    ok = len(got) == want_count and (not got or got[0] == want_first)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("none", 3, 0, [])
    test("five", 5, 10, ["Q....", "..Q..", "....Q", ".Q...", "...Q."])
    test("six", 6, 4, [".Q....", "...Q..", ".....Q", "Q.....", "..Q...", "....Q."])


main()

# follow-up:
# 1. count only (LC 52) -> same dfs without the board, return the sum
# 2. bitmask flags -> avail = free columns of the row, take the lowest bit p each time
# 3. one solution only -> dfs returns True at the first full board
# 4. sudoku solver (LC 37) -> same flags per row, column and box
