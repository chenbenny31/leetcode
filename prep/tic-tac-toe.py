"""
n x n board, two player take turns, move(row, col, player) places a mark
return when player has n in row/col/diag, else 0

clarify:
    valid move: cell is empty and in range
    after win, no more moves
    O(1) per move
    diag -> main(row == col) and anti (row + col == n - 1)
"""

# +1/-1 count on rows[i]/cols[i]/diag/anti
class TicTacToe:
    def __init__(self, n):
        self.n = n
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.anti = 0

    def move(self, r, c, player):
        add = 1
        if player == 2:
            add = -1
        self.rows[r] += add
        self.cols[c] += add
        if r == c:
            self.diag += add
        if r + c == self.n - 1:
            self.anti += add

        n = self.n
        if (abs(self.rows[r]) == n or abs(self.cols[c]) == n
                or abs(self.diag) == n or abs(self.anti) == n):
            return player
        return 0

def play(n, moves):
    game = TicTacToe(n)
    result = 0
    for m in moves:
        result = game.move(m[0], m[1], m[2])
    return result

def test(label, n, moves, want):
    get = play(n, moves)
    ok = get == want
    print(label, "PASS" if ok else "FAIL")

def main():
    test("one-cell", 1, [[0, 0, 1]], 1)
    test("row", 2, [[0, 0, 1], [1, 0, 2], [0, 1, 1]], 1)
    test("col", 2, [[0, 0, 2], [0, 1, 1], [1, 0, 2]], 2)
    test("diag", 2, [[0, 0, 1], [0, 1, 2], [1, 1, 1]], 1)
    test("anti", 2, [[0, 1, 1], [0, 0, 2], [1, 0, 1]], 1)
    test("mixed-line", 2, [[0, 0, 1], [0, 1, 2]], 0)
    test("no-win", 3, [[0, 0, 1], [1, 1, 2], [0, 1, 1]], 0)

main()

# bigger board, k in row wins -> count from last move in 4 directions
# undo -> subtract the add

DIRS = [(0, 1), (1, 0), (1, 1), (1, -1)]

class TicTacToeK:
    def __init__(self, n, k):
        self.n = n
        self.k = k
        self.board = [[0] * n for _ in range(n)]

    # count matching neighbors on one side of this new mark
    def count_dir(self, r, c, dr, dc, player):
        cnt = 0
        for _ in range(self.k - 1):
            r += dr
            c += dc
            if not (0 <= r < self.n and 0 <= c < self.n):
                break
            if self.board[r][c] != player:
                break
            cnt += 1
        return cnt

    def move(self, r, c, player):
        self.board[r][c] = player

        for dr, dc in DIRS:
            cnt = 1
            cnt += self.count_dir(r, c, dr, dc, player)
            cnt += self.count_dir(r, c, -dr, -dc, player)
            if cnt >= self.k:
                return player
        return 0

def test(label, n, k, moves, want):
    game = TicTacToeK(n, k)
    get = []
    for r, c, player in moves:
        get.append(game.move(r, c, player))
    print(label, "PASS" if get == want else "FAIL")
