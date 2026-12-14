# LC 36 Valid Sudoku (Medium) — seen flags per row, column, box
# is a partially filled 9x9 board valid? each row, column and 3x3 box must hold digits
# 1-9 without repeats; '.' is empty
#
# clarify:
# solvable needed? -> no, only the filled cells are checked
# cell values -> '1'..'9' or '.', assume no other char
# board size -> always 9x9


# core idea: one pass; each digit marks its row, column and box
# T: O(81), S: O(81)
def is_valid_sudoku(board):
    # rows[r][digit] = digit already in row r (digit 0..8); same for cols and boxes
    rows = []
    cols = []
    boxes = []
    for _ in range(9):
        rows.append([False] * 9)
        cols.append([False] * 9)
        boxes.append([False] * 9)
    for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                continue
            # '1'..'9' -> 0..8
            digit = ord(board[r][c]) - ord("1")
            # box index 0..8, row-major
            box = (r // 3) * 3 + c // 3
            if rows[r][digit] or cols[c][digit] or boxes[box][digit]:
                return False
            rows[r][digit] = True
            cols[c][digit] = True
            boxes[box][digit] = True
    return True


# ==================== follow-up 1 ====================
# less memory -> one int bitmask per row / column / box, bit d = digit seen

# T: O(81), S: O(27) ints
def is_valid_sudoku_bits(board):
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9
    for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                continue
            bit = 1 << (ord(board[r][c]) - ord("1"))
            box = (r // 3) * 3 + c // 3
            if rows[r] & bit or cols[c] & bit or boxes[box] & bit:
                return False
            rows[r] |= bit
            cols[c] |= bit
            boxes[box] |= bit
    return True


# ==================== follow-up 2 ====================
# solve it (LC 37) -> backtrack the empty cells with the same three tables

# fills board in place, False if it has no solution. T: O(9^empty), S: O(81)
def solve_sudoku(board):
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9
    # (r, c) of every '.'
    empty = []
    for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                empty.append((r, c))
                continue
            bit = 1 << (ord(board[r][c]) - ord("1"))
            box = (r // 3) * 3 + c // 3
            # the givens already clash
            if rows[r] & bit or cols[c] & bit or boxes[box] & bit:
                return False
            rows[r] |= bit
            cols[c] |= bit
            boxes[box] |= bit

    def backtrack(pos):
        if pos == len(empty):
            return True
        r, c = empty[pos]
        box = (r // 3) * 3 + c // 3
        for digit in range(9):
            bit = 1 << digit
            if rows[r] & bit or cols[c] & bit or boxes[box] & bit:
                continue
            board[r][c] = chr(ord("1") + digit)
            rows[r] |= bit
            cols[c] |= bit
            boxes[box] |= bit
            if backtrack(pos + 1):
                return True
            # unmark on the way back
            board[r][c] = "."
            rows[r] ^= bit
            cols[c] ^= bit
            boxes[box] ^= bit
        return False

    return backtrack(0)


# ==================== tests ====================


# cells = (r, c, digit) placed on an otherwise empty board
def test(label, cells, want):
    board = []
    for _ in range(9):
        board.append(["."] * 9)
    for r, c, digit in cells:
        board[r][c] = str(digit)
    ok = is_valid_sudoku(board) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ok", [(0, 0, 5), (4, 4, 5)], True)
    test("row", [(0, 0, 5), (0, 8, 5)], False)
    test("col", [(0, 0, 5), (8, 0, 5)], False)
    test("box", [(0, 0, 5), (1, 1, 5)], False)


main()

# follow-up:
# 1. less memory -> one int bitmask per row / column / box, bit d = digit seen
# 2. solve it (LC 37) -> backtrack the empty cells with the same three tables
# 3. faster solver -> pick the empty cell with the fewest free digits first
# 4. n^2 x n^2 board -> box = (r // n) * n + c // n, tables of size n^2
