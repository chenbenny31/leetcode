# 02 · Connect Four (game-style DSA classic, Medium) — count from the last piece
# rows x cols board, empty at the start; drop(col, player) lets the piece fall to the
# lowest empty cell of col. Return the player if that piece makes k in a line
# (horizontal, vertical or diagonal), 0 if not, -1 if the move is invalid
#
# clarify:
# invalid -> col out of range or full: return -1, board unchanged (assumption)
# k -> 4 in the real game; kept a parameter
# turns -> not enforced here, the caller alternates (ask)
# only the new piece is checked -> any new line must go through it

# one direction per line: horizontal, vertical, two diagonals
DIRS = [(0, 1), (1, 0), (1, 1), (1, -1)]


# core idea: the piece lands at row height[col]; count the same player both ways from it
# T: O(k) per drop, S: O(rows * cols)
class ConnectFour:
    def __init__(self, rows, cols, k):
        self.rows = rows
        self.cols = cols
        self.k = k
        # board[r][c] = 0 empty, else the player; row 0 is the bottom
        self.board = [[0] * cols for _ in range(rows)]
        # height[c] = num of pieces in column c = row the next piece lands in
        self.height = [0] * cols

    # pieces of player in a line from (r, c) going (dr, dc); (r, c) itself not counted
    def count_dir(self, r, c, dr, dc, player):
        count = 0
        r += dr
        c += dc
        while 0 <= r < self.rows and 0 <= c < self.cols:
            if self.board[r][c] != player:
                break
            count += 1
            r += dr
            c += dc
        return count

    def drop(self, col, player):
        if col < 0 or col >= self.cols or self.height[col] == self.rows:
            return -1
        r = self.height[col]
        self.height[col] += 1
        self.board[r][col] = player

        for dr, dc in DIRS:
            line = 1 + self.count_dir(r, col, dr, dc, player)
            line += self.count_dir(r, col, -dr, -dc, player)
            if line >= self.k:
                return player
        return 0


# plays [col, player] drops in order; returns what the last drop returned
def play(rows, cols, k, moves):
    game = ConnectFour(rows, cols, k)
    result = 0
    for m in moves:
        result = game.drop(m[0], m[1])
    return result


def test(label, rows, cols, k, moves, want):
    ok = play(rows, cols, k, moves) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-piece-k1", 1, 1, 1, [[0, 1]], 1)
    test("horizontal", 1, 2, 2, [[0, 1], [1, 1]], 1)
    test("vertical", 2, 1, 2, [[0, 1], [0, 1]], 1)
    test("diagonal", 2, 2, 2, [[0, 1], [1, 2], [1, 1]], 1)
    test("anti-diagonal", 2, 2, 2, [[1, 1], [0, 2], [0, 1]], 1)
    test("last-piece-in-middle", 1, 3, 3, [[0, 1], [2, 1], [1, 1]], 1)
    test("blocked-by-other", 1, 3, 2, [[0, 1], [1, 2], [2, 1]], 0)
    test("column-full", 1, 1, 2, [[0, 1], [0, 2]], -1)
    test("out-of-range", 1, 1, 2, [[5, 1]], -1)


main()

# follow-up:
# 1. enforce turns -> store the next player, return -1 for a drop out of turn
# 2. draw -> count pieces; rows * cols pieces and no win means a draw
# 3. undo -> stack of columns; pop: height[c] -= 1, clear board[height[c]][c]
# 4. gomoku (no gravity) -> place at (r, c), same 4-direction count
# 5. computer player -> try each column, score it, minimax a few plies deep
