# LC 79 Word Search (Medium) — grid DFS backtracking, mark the cell in place
# return if word is a path of 4-adjacent cells in board, each cell used at most once
#
# clarify:
# 4 directions only -> no diagonals
# cell used once per path -> mark while on path, restore after
# case-sensitive -> compare chars as is
# board / word non-empty -> board[0] is safe
# may board be modified temporarily? -> yes; else visited matrix

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# core idea: DFS from every cell, one letter per step; mark cell on path, restore after
# T: O(m * n * 3^L), S: O(L) — L = word len; 3 = directions minus the one we came from
def exist(board, word):
    m = len(board)
    n = len(board[0])

    # True if word[pos:] starts at cell (r, c)
    def dfs(r, c, pos):
        if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != word[pos]:
            return False
        if pos == len(word) - 1:
            return True
        letter = board[r][c]
        # '#' marks the cell as used on the cur path
        board[r][c] = "#"
        found = False
        for dr, dc in DIRS:
            if dfs(r + dr, c + dc, pos + 1):
                found = True
                break
        # restore before returning, found or not
        board[r][c] = letter
        return found

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0):
                return True
    return False


# ==================== tests ====================


def test(label, board, word, want):
    # each row is given as a str
    grid = []
    for row in board:
        grid.append(list(row))
    ok = exist(grid, word) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("snake-path", ["ab", "dc"], "abcd", True)
    test("cell-reuse", ["ab"], "aba", False)
    test("missing-letter", ["ab", "cd"], "az", False)
    test("single-cell", ["q"], "q", True)


main()


# ==================== follow-up 3 ====================
# prune first -> board lacks a letter cnt = False; search from the rarer end


# T: O(m * n + L) before the search; same worst case
def exist_pruned(board, word):
    # have[letter] = copies on the board
    have = {}
    for row in board:
        for letter in row:
            have[letter] = have.get(letter, 0) + 1
    need = {}
    for letter in word:
        need[letter] = need.get(letter, 0) + 1
    for letter in need:
        if have.get(letter, 0) < need[letter]:
            return False
    # fewer start cells = fewer branches
    if have[word[0]] > have[word[-1]]:
        word = word[::-1]

    m = len(board)
    n = len(board[0])

    # True if word[pos:] starts at cell (r, c)
    def dfs(r, c, pos):
        if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != word[pos]:
            return False
        if pos == len(word) - 1:
            return True
        letter = board[r][c]
        # '#' marks the cell as used on the cur path
        board[r][c] = "#"
        found = False
        for dr, dc in DIRS:
            if dfs(r + dr, c + dc, pos + 1):
                found = True
                break
        # restore before returning, found or not
        board[r][c] = letter
        return found

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0):
                return True
    return False

# follow-up:
# 1. many words on one board (LC 212) -> trie of words, one DFS per cell walks the trie
# 2. board must not be modified -> a separate visited matrix instead of '#'
