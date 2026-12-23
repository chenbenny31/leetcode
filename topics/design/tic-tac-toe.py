# problem:
# LC 348 Design Tic-Tac-Toe (Medium)
# n x n board; move(row, col, player) returns the player who completes a row, column
# or diagonal with that mark, else 0

# clarify:
# taken cell or off the board -> not expected (LC), not checked
# player values -> 1 or 2
# no winner after the move -> 0
# moves after a win -> not expected, the counts are never reset

# design:
# signed line counts
# one signed count per row, column, diagonal: +1 player 1, -1 player 2


# T: O(1) per move, S: O(n)
class TicTacToe:
    def __init__(self, n):
        self.n = n
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.anti = 0

    def move(self, row, col, player):
        delta = 1 if player == 1 else -1
        self.rows[row] += delta
        self.cols[col] += delta
        if row == col:
            self.diag += delta
        if row + col == self.n - 1:
            self.anti += delta
        for score in [self.rows[row], self.cols[col], self.diag, self.anti]:
            if abs(score) == self.n:
                return player
        return 0


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    game = TicTacToe(2)
    test("first", game.move(0, 0, 1), 0)
    test("second", game.move(0, 1, 2), 0)
    test("win", game.move(1, 1, 1), 1)


main()


# follow-up:
# 1. reject duplicate moves -> keep occupied cells
# 2. undo -> store move history and subtract the signed delta
