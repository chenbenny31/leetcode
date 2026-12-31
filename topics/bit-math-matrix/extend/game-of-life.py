# problem:
# LC 289 Game of Life
# Apply one simultaneous Conway update in place

# clarify:
# neighbors -> eight directions, outside is dead

# design:
# old state in bit 0, new in bit 1, then shift right


# in place
# T: O(mn), S: O(1)
def game_of_life(board):
    m = len(board)
    n = len(board[0])
    for r in range(m):
        for c in range(n):
            live = 0
            for nr in range(max(r - 1, 0), min(r + 2, m)):
                for nc in range(max(c - 1, 0), min(c + 2, n)):
                    live += board[nr][nc] & 1
            live -= board[r][c] & 1
            if live == 3 or (live == 2 and board[r][c] & 1):
                board[r][c] |= 2
    for r in range(m):
        for c in range(n):
            board[r][c] >>= 1


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    board = [[1, 1], [1, 0]]
    game_of_life(board)
    test("birth", board, [[1, 1], [1, 1]])
    board = [[1]]
    game_of_life(board)
    test("single", board, [[0]])


main()


# follow-up:
# 1. infinite board -> count live neighbors in a sparse map
# 2. related problem -> bit-math-matrix/must/spiral-matrix.py
