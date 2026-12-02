# 05 · Minesweeper (game-style DSA, Medium) — LC 529, reveal with BFS
# board chars: 'M' mine, 'E' unrevealed empty, 'B' revealed blank, '1'-'8' revealed
# count, 'X' revealed mine. click = [r, c] on an 'M' or 'E'. Return the board after the
# click: a mine becomes 'X'; an empty cell with k adjacent mines becomes digit k; one
# with none becomes 'B' and reveals its 8 neighbors the same way
#
# clarify:
# the click is on 'M' or 'E' -> LC guarantees it
# neighbors -> all 8 directions
# a digit stops the spread; only 'B' cells spread
# big blank area -> BFS with a queue, so no deep recursion

from collections import deque


# mines among the 8 neighbors of (r, c)
def adjacent_mines(board, r, c):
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


# core idea: BFS from the click; a cell becomes a digit or 'B', only 'B' pushes neighbors
# T: O(m * n), S: O(m * n)
def update_board(board, click):
    r = click[0]
    c = click[1]
    if board[r][c] == "M":
        board[r][c] = "X"
        return board

    m = len(board)
    n = len(board[0])
    # revealed cells whose neighbors are not handled yet
    q = deque()
    board[r][c] = "B"
    q.append((r, c))
    while q:
        cur_r, cur_c = q.popleft()
        mines = adjacent_mines(board, cur_r, cur_c)
        if mines > 0:
            board[cur_r][cur_c] = str(mines)
            continue
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr = cur_r + dr
                nc = cur_c + dc
                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue
                if board[nr][nc] != "E":
                    continue
                # marked when pushed, so each cell is pushed once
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

# follow-up:
# 1. recursive DFS -> shorter; a big blank board passes Python's ~1000-frame limit
# 2. generate the board -> place mines at random distinct cells, then digits per cell
# 3. first click is never a mine -> place the mines after the first click, skip that cell
# 4. game won -> track unrevealed non-mine cells; 0 left means won
