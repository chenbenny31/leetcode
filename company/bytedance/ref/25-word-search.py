# 25 · Word Search (LC 79, Medium) — Backtracking
# Adapted from select/py/extend/12-backtracking/04-word-search.py
# return if word is a path of 4-adjacent cells in board, each cell used at most once
#
# clarify:
# 4 directions only -> no diagonals
# cell used once per path -> mark while on path, restore after
# case-sensitive -> compare chars as is
# board / word non-empty -> board[0] is safe
# may board be modified temporarily? -> yes; else visited matrix

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn * 3^L), S: O(L)  # word length L
# core idea: match one letter per step and restore each cell on the way back.
def exist(board, word):
    m = len(board)
    n = len(board[0])
    if len(word) > m * n:
        return False

    # True if word[pos:] starts at cell (r, c)
    def dfs(r, c, pos):
        if not (0 <= r < m and 0 <= c < n):
            return False
        if board[r][c] != word[pos]:
            return False
        if pos == len(word) - 1:
            return True

        # Mark only the current path. Other paths may reuse this cell.
        letter = board[r][c]
        board[r][c] = "#"
        found = False
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if dfs(nr, nc, pos + 1):
                found = True
                break

        # Restore the board on both success and failure.
        board[r][c] = letter
        return found

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0):
                return True
    return False


# ==================== tests ====================


def test(label, board, word, want):
    # each row is given as a str
    grid = []
    for row in board:
        grid.append(list(row))
    original = []
    for row in grid:
        original.append(row[:])
    ok = exist(grid, word) == want and grid == original
    print(label, "PASS" if ok else "FAIL")


def main():
    test("snake-path", ["ab", "dc"], "abcd", True)
    test("too-long", ["ab"], "aba", False)
    test("cell-reuse", ["abc"], "aba", False)
    test("missing-letter", ["ab", "cd"], "az", False)
    test("case-sensitive", ["A"], "a", False)
    test("diagonal", ["ab", "cd"], "ad", False)
    test("single-cell", ["q"], "q", True)


main()
