# problem:
# LC 130 Surrounded Regions (Medium)
# in place, flip every 'O' region not 4-connected to the border into 'X'

# clarify:
# connectivity -> 4 directions, a diagonal does not link
# output -> the board is modified in place
# cells -> only 'X' and 'O' ('S' is the temporary mark)
# empty board -> not expected (LC: m, n >= 1)

# design:
# BFS from the border
# mark the 'O's reachable from the border as safe, then flip the rest


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(R*C), S: O(R*C)
def solve(board):
    m = len(board)
    n = len(board[0])
    queue = deque()
    for r in range(m):
        for c in range(n):
            if r in (0, m - 1) or c in (0, n - 1):
                if board[r][c] == "O":
                    board[r][c] = "S"
                    queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == "O":
                board[nr][nc] = "S"
                queue.append((nr, nc))
    for row in board:
        for j in range(n):
            row[j] = "O" if row[j] == "S" else "X"


def test(label, board, want):
    solve(board)
    got = board
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test(
        "flip",
        [['X', 'X', 'X'], ['X', 'O', 'X'], ['X', 'X', 'X']],
        [['X', 'X', 'X'], ['X', 'X', 'X'], ['X', 'X', 'X']]
    )
    test(
        "border-linked",
        [['X', 'X', 'X'], ['X', 'O', 'X'], ['X', 'O', 'X']],
        [['X', 'X', 'X'], ['X', 'O', 'X'], ['X', 'O', 'X']]
    )
    test(
        "diagonal-only",
        [['O', 'X', 'X'], ['X', 'O', 'X'], ['X', 'X', 'X']],
        [['O', 'X', 'X'], ['X', 'X', 'X'], ['X', 'X', 'X']]
    )


main()


# follow-up:
# 1. count captured cells -> increment when flipping an unmarked O
# 2. include diagonals -> expand DIRS to eight moves
