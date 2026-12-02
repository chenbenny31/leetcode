# 04 · Game of Life (game-style DSA, Medium) — LC 289, in place with two-bit states
# board of 0 (dead) and 1 (live); update every cell at the same time: a live cell with
# 2 or 3 live neighbors lives, otherwise dies; a dead cell with exactly 3 live
# neighbors becomes live. 8 neighbors; cells outside the board are dead
#
# clarify:
# in place? -> LC asks for it; a copy of the board is O(m * n) extra and also fine
# edges -> no wrap-around (the torus board is a follow-up)
# empty board -> nothing to do


# core idea: bit 0 = state now, bit 1 = next state; read neighbors with & 1, then shift
# T: O(m * n), S: O(1)
def game_of_life(board):
    m = len(board)
    if m == 0:
        return
    n = len(board[0])

    for r in range(m):
        for c in range(n):
            live = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr = r + dr
                    nc = c + dc
                    if nr < 0 or nr >= m or nc < 0 or nc >= n:
                        continue
                    # & 1: a cell already updated still shows its old state
                    live += board[nr][nc] & 1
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

# follow-up:
# 1. not in place -> copy the board, read the copy, write the board
# 2. torus (edges wrap) -> nr = (r + dr + m) % m, nc = (c + dc + n) % n
# 3. infinite board, few live cells -> set of live cells + dict cell -> neighbor count
# 4. k generations -> loop k times; a repeated board (hash it) means a cycle
