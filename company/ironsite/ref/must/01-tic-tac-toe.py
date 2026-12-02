# 01 · Design Tic-Tac-Toe (game-style DSA, Medium) — LC 348, line counts
# n x n board; players 1 and 2 take turns; move(row, col, player) places a mark and
# returns the player who now has n in a row (a row, a column or either diagonal), else 0
#
# clarify:
# moves are valid -> the cell is empty and in range (LC guarantees it; ask)
# after a win -> no more moves come (assumption)
# O(1) per move? -> counts instead of a board scan; scanning the 4 lines is O(n), also ok
# diagonals -> main (row == col) and anti (row + col == n - 1)


# core idea: +1 / -1 per player on its row, column, diagonal counters; |count| == n wins
# T: O(1) per move, S: O(n)
class TicTacToe:
    def __init__(self, n):
        self.n = n
        # rows[r] = (marks of player 1) - (marks of player 2) in row r
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.anti = 0

    def move(self, row, col, player):
        add = 1
        if player == 2:
            add = -1
        self.rows[row] += add
        self.cols[col] += add
        if row == col:
            self.diag += add
        if row + col == self.n - 1:
            self.anti += add

        n = self.n
        if abs(self.rows[row]) == n or abs(self.cols[col]) == n:
            return player
        if abs(self.diag) == n or abs(self.anti) == n:
            return player
        return 0


# plays [row, col, player] moves in order; returns what the last move returned
def play(n, moves):
    game = TicTacToe(n)
    result = 0
    for m in moves:
        result = game.move(m[0], m[1], m[2])
    return result


def test(label, n, moves, want):
    ok = play(n, moves) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-cell", 1, [[0, 0, 1]], 1)
    test("row", 2, [[0, 0, 1], [1, 0, 2], [0, 1, 1]], 1)
    test("column", 2, [[0, 0, 2], [0, 1, 1], [1, 0, 2]], 2)
    test("diagonal", 2, [[0, 0, 1], [0, 1, 2], [1, 1, 1]], 1)
    test("anti-diagonal", 2, [[0, 1, 1], [0, 0, 2], [1, 0, 1]], 1)
    test("mixed-line", 2, [[0, 0, 1], [0, 1, 2]], 0)
    test("no-win-yet", 3, [[0, 0, 1], [1, 1, 2], [0, 1, 1]], 0)


main()

# follow-up:
# 1. bigger board, k in a row wins -> count from the last move in 4 directions (must/02)
# 2. undo(row, col, player) -> subtract the same add from the same counters
# 3. reject invalid moves -> keep the board; refuse a taken cell or a wrong turn
# 4. who wins with perfect play on 3 x 3 -> minimax over the boards, memo by board
