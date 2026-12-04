"""
m x n board, empty init; drop(c, player) fall to the lowest empty cell of col
return the player if piece make in a line (r, c, diag) 0 if not, -1 if invalid

clarify:
    invalid -> out fo range/full
    turns enforce by caller
    only check new pieces
"""

DIRS = [(0, 1), (1, 0), (1, 1), (1, -1)]

# piece langs at row height[col], count the same player both ways
class ConnectFour:
    def __init__(self, m, n, k):
        self.m = m
        self.n = n
        self.k = k
        self.board = [[0] * n for _ in range(m)]
        self.height = [0] * n  # height[c] = num of pieces in col-c, next row to land in

    def count_dir(self, r, c, dr, dc, player):
        cnt = 0
        r += dr
        c += dc
        while 0 <= r < self.m and 0 <= c < self.n:
            if self.board[r][c] != player:
                break
            cnt += 1
            r += dr
            c += dc
        return cnt

    def drop(self, c, player):
        if c < 0 or c >= self.n or self.height[c] == self.m:
            return -1
        r = self.height[c]
        self.height[c] += 1
        self.board[r][c] = player

        for dr, dc in DIRS:
            line = 1 + self.count_dir(r, c, dr, dc, player)
            line += self.count_dir(r, c, -dr, -dc, player)
            if line >= self.k:
                return player
        return 0


def play(r, c, k, moves):
    game = ConnectFour(r, c, k)
    result = 0
    for m in moves:
        result = game.drop(m[0], m[1])
    return result

def test(label, r, c, k, moves, want):
    get = play(r, c, k, moves)
    ok = get == want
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

# enforce turn -> store next player
# undo -> stack of cols, height[c] -= 1
# computer player -> try each col, score, minimax
