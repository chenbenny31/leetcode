# problem:
# LC 37 Sudoku Solver (Hard)
# fill the '.' cells in place so that each row, column and 3x3 box has 1-9 once

# clarify:
# conflicting given digits -> return False
# several solutions -> the first one found is kept
# no solution -> board is left as given

# design:
# backtracking with used tables
# backtrack through empty cells, pruning by row, column and box masks


# fills board in place, False if it has no solution
# T: O(9^empty), S: O(81)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    rows = ["534678912", "672195348", "198342567", "859761423", "426853791",
            "713924856", "961537284", "287419635", "345286179"]
    board = [list(row) for row in rows]
    board[0][0] = "."
    test("fill", solve_sudoku(board) and board[0][0] == "5", True)
    test("solved", solve_sudoku(board), True)
    board[0][0] = board[0][1]
    test("invalid", solve_sudoku(board), False)


main()


# follow-up:
# 1. all solutions -> copy each completed board and keep searching
# 2. related problem -> arrays-hashing/must/valid-sudoku.py
