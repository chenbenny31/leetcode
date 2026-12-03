"""
board of 0(dead) and 1(live), update every cell at the same time
live cell has 2 or 3 live neighbors, otherwise dies
dead cell with exact 3 live neighbors become live, outside board cells are dead

clariy:
    allow in-place modify
    empty board -> return
"""

def game_of_life(board):
    m = len(board)
    if m == 0:
        return
    n = len(board[0])

    for r in range(m):
        for c in range(n):
            live = 0
            for dr in (-1, 0, +1):
                for dc in (-1, 0, +1):
                    if dr == 0 and dc == 0:
                        continue
                    nr = r + dr
                    nc = c + dc
                    if nr < 0 or nr >= m or nc < 0 or nc >= n:
                        continue
                    live += board[nr][nc] & 1  # & 1: updated cell show old state
            
            alive = board[r][c] & 1
            if alive == 1 and (live == 2 or live == 3):
                board[r][c] |= 2
            if alive == 0 and live == 3:
                board[r][c] |= 2

    for r in range(m):
        for c in range(n):
            board[r][c] >>= 1

def test(label, board, want):
    game_of_life(board)
    print(label, "PASS" if board == want else "FAIL")


def main():
    test("empty", [], [])
    test("lonely-dies", [[1]], [[0]])
    test("dead-stays", [[0]], [[0]])
    test("two-neighbors-no-birth", [[1, 0, 1]], [[0, 0, 0]])
    test("birth-with-3", [[1, 1], [1, 0]], [[1, 1], [1, 1]])
    test("block-stays", [[1, 1], [1, 1]], [[1, 1], [1, 1]])
    test("overcrowded", [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
         [[1, 0, 1], [0, 0, 0], [1, 0, 1]])
    test("blinker", [[0, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [1, 1, 1], [0, 0, 0]])


main()

