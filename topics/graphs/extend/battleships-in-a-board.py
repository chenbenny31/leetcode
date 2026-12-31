# problem:
# LC 419 Battleships in a Board
# Count straight horizontal or vertical ships marked X

# clarify:
# different ships -> never touch orthogonally

# design:
# count only cells with no occupied neighbor above or to the left


# T: O(mn), S: O(1)
def count_battleships(board):
    count = 0
    for r, row in enumerate(board):
        for c, cell in enumerate(row):
            if cell != "X":
                continue
            if r and board[r - 1][c] == "X":
                continue
            if c and row[c - 1] == "X":
                continue
            count += 1
    return count


def test(label, board, want):
    ok = count_battleships(board) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ships", ['X..X', '...X'], 2)
    test("empty", ['..'], 0)
    test("horizontal", ["XX"], 1)


main()


# follow-up:
# 1. arbitrary shapes -> count connected components
# 2. related problem -> graphs/must/number-of-islands.py
