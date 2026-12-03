
from collections import deque

def adj_mines(board, r, c):
    m = len(board)
    n = len(board[0])
    mines = 0

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            if board[nr][nc] == "M":
                mines += 1
    return mines

# BFS from the click, cell becomes digit or 'B', only 'B' pushes neighbors
def update_board(board, click):
    r = click[0]
    c = click[1]
    if board[r][c] == "M":
        board[r][c] = "X"
        return board

    m = len(board)
    n = len(board[0])
    q = deque()
    board[r][c] = "B"
    q.append((r, c))
    while q:
        cr, cc = q.popleft()
        mines = adj_mines(board, cr, cc)
        if mines > 0:
            board[cr][cc] = str(mines)
            continue

        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr = cr + dr
                nc = cc + dc
                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue
                if board[nr][nc] != "E":
                    continue
                # mark on push
                board[nr][nc] = "B"
                q.append((nr, nc))
    return board

def test(label, board, click, want):
    ok = update_board(board, click) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("click-mine", [["M"]], [0, 0], [["X"]])
    test("one-cell-blank", [["E"]], [0, 0], [["B"]])
    test("digit", [["E", "M"]], [0, 0], [["1", "M"]])
    test("diagonal-counts", [["E", "E"], ["E", "M"]], [0, 0], [["1", "E"], ["E", "M"]])
    test("count-two", [["M", "E", "M"]], [0, 1], [["M", "2", "M"]])
    test("blank-spreads", [["E", "E", "E"]], [0, 0], [["B", "B", "B"]])
    test("digit-stops-spread", [["E", "E", "M", "E"]], [0, 0], [["B", "1", "M", "E"]])


main()

