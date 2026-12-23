# problem:
# LC 212 Word Search II (Hard)
# return every word from words that can be traced on the board through 4-adjacent cells,
# each cell used at most once per word; any order

# clarify:
# chars -> lowercase letters
# a word found on two paths -> report it once
# may the board be changed -> yes, restored before returning

# design:
# trie + grid backtracking
# trie of all words + one DFS per start cell that walks board and trie in step, so a
# dead prefix stops at once


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


class TrieNode:
    def __init__(self):
        # children[c] = the node one char c further
        self.children = {}
        # the word ending here, "" if none; cleared once found so it is reported once
        self.word = ""


def build_trie(words):
    root = TrieNode()
    for word in words:
        cur = root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.word = word
    return root


# T: O(m * n * 4 * 3^(L-1)), S: O(total letters)
def find_words(board, words):
    root = build_trie(words)
    m = len(board)
    n = len(board[0])
    found = []

    # extend the path to (r, c) if the trie has that letter
    def dfs(r, c, node):
        if not (0 <= r < m and 0 <= c < n) or board[r][c] == "#":
            return
        ch = board[r][c]
        if ch not in node.children:
            return
        nxt = node.children[ch]
        if nxt.word:
            found.append(nxt.word)
            nxt.word = ""
        # '#' marks the cell as used on the cur path; restored on the way back
        board[r][c] = "#"
        for dr, dc in DIRS:
            dfs(r + dr, c + dc, nxt)
        board[r][c] = ch

    for r in range(m):
        for c in range(n):
            dfs(r, c, root)
    return found


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    # c a
    # s t
    board = [["c", "a"], ["s", "t"]]
    words = ["cat", "cats", "tac", "cac"]
    test("shared", sorted(find_words(board, words)), ['cat', 'cats', 'tac'])
    test("no-reuse", find_words([['a', 'b']], ['aba']), [])
    test("deduplicate", find_words([['a', 'a'], ['a', 'a']], ['aaa']), ['aaa'])


main()


# ==================== follow-up 1 ====================
# prune finished branches -> after the DFS, delete a child with no word, no children

def find_words_pruned(board, words):
    root = build_trie(words)
    m = len(board)
    n = len(board[0])
    found = []

    def dfs(r, c, node):
        if not (0 <= r < m and 0 <= c < n):
            return
        ch = board[r][c]
        # "#" is never a child, so used cells stop here too
        if ch not in node.children:
            return
        nxt = node.children[ch]
        if nxt.word:
            found.append(nxt.word)
            nxt.word = ""
        board[r][c] = "#"
        for dr, dc in DIRS:
            dfs(r + dr, c + dc, nxt)
        board[r][c] = ch
        # nothing left to find below: later starts skip this branch
        if not nxt.word and not nxt.children:
            del node.children[ch]

    for r in range(m):
        for c in range(n):
            dfs(r, c, root)
    return found

# follow-up:
# 2. single word (LC 79) -> same DFS with a position in the word, no trie: word-search
# 3. 8 neighbors (Boggle) -> add the 4 diagonals to DIRS
