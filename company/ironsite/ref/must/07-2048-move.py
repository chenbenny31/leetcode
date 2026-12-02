# 07 · 2048, One Move (game-style DSA classic, Medium) — slide, merge once, pad
# n x n board of tiles, 0 = empty. slide_board(board, d), d in "L" "R" "U" "D", slides
# every tile as far as it goes; two equal tiles that meet merge into their sum.
# A tile merges at most once per move, and the pair nearest the wall merges first:
# [2, 2, 2, 0] left -> [4, 2, 0, 0]; [2, 2, 2, 2] left -> [4, 4, 0, 0]
#
# clarify:
# new random tile after the move -> not part of this function (follow-up)
# score -> not asked (follow-up)
# nothing can move -> the board comes back unchanged


# one line slid toward idx 0: drop the zeros, merge equal neighbors once, pad with 0
# T: O(n), S: O(n)
def slide_line(line):
    tiles = []
    for v in line:
        if v != 0:
            tiles.append(v)

    out = []
    idx = 0
    while idx < len(tiles):
        if idx + 1 < len(tiles) and tiles[idx] == tiles[idx + 1]:
            # both tiles are used up, so the new tile cannot merge again this move
            out.append(2 * tiles[idx])
            idx += 2
        else:
            out.append(tiles[idx])
            idx += 1

    while len(out) < len(line):
        out.append(0)
    return out


# core idea: read each line starting at the wall the tiles move to, slide it, write back
# T: O(n^2), S: O(n)
def slide_board(board, d):
    n = len(board)
    for k in range(n):
        # cells of line k, the one at the wall first
        cells = []
        for pos in range(n):
            if d == "L":
                cells.append((k, pos))
            elif d == "R":
                cells.append((k, n - 1 - pos))
            elif d == "U":
                cells.append((pos, k))
            else:
                cells.append((n - 1 - pos, k))

        line = []
        for r, c in cells:
            line.append(board[r][c])
        slid = slide_line(line)
        for pos in range(n):
            r, c = cells[pos]
            board[r][c] = slid[pos]
    return board


def test_line(label, line, want):
    ok = slide_line(line) == want
    print(label, "PASS" if ok else "FAIL")


def test(label, board, d, want):
    ok = slide_board(board, d) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test_line("empty", [0, 0], [0, 0])
    test_line("slide", [0, 2], [2, 0])
    test_line("no-merge", [2, 4], [2, 4])
    test_line("merge", [2, 2], [4, 0])
    test_line("merge-over-gap", [2, 0, 2], [4, 0, 0])
    test_line("merge-once", [2, 2, 2, 0], [4, 2, 0, 0])
    test_line("two-pairs", [2, 2, 2, 2], [4, 4, 0, 0])
    test_line("new-tile-stays", [4, 2, 2], [4, 4, 0])
    test("left", [[0, 2], [2, 2]], "L", [[2, 0], [4, 0]])
    test("right", [[0, 2], [2, 2]], "R", [[0, 2], [0, 4]])
    test("up", [[0, 2], [2, 2]], "U", [[2, 4], [0, 0]])
    test("down", [[0, 2], [2, 2]], "D", [[0, 0], [2, 4]])
    test("right-merges-near-wall", [[2, 2, 2], [0, 0, 0], [0, 0, 0]], "R",
         [[0, 2, 4], [0, 0, 0], [0, 0, 0]])


main()

# follow-up:
# 1. score -> slide_line also returns the sum of the merged tiles
# 2. did anything move -> compare the board before and after; only then add a tile
# 3. add a tile -> collect the empty cells, pick one with random.choice, put 2 (or 4)
# 4. game over -> no empty cell and no two equal neighbors in any row or column
