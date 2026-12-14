# LC 208 Implement Trie (Prefix Tree) (Medium) — dict children + an end flag
# insert(word); search(word): was this exact word inserted; startsWith(prefix): does
# some inserted word start with prefix
#
# clarify:
# chars -> lowercase letters
# empty str -> not given


class TrieNode:
    def __init__(self):
        # children[c] = the node one char c further
        self.children = {}
        # a word ends at this node
        self.end = False


# core idea: one node per prefix; insert walks and creates nodes, the queries only walk
# T: O(len) per call, S: O(total chars inserted)
class Trie:
    def __init__(self):
        self.root = TrieNode()

    # the node reached by walking s, or None if s leaves the trie
    def walk(self, s):
        node = self.root
        for c in s:
            if c not in node.children:
                return None
            node = node.children[c]
        return node

    def insert(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end = True

    def search(self, word):
        node = self.walk(word)
        return node is not None and node.end

    def startsWith(self, prefix):
        return self.walk(prefix) is not None


# ==================== follow-up 1 ====================
# "." wildcard (LC 211) -> at a ".", DFS into every child

# LC 211: "." matches any one letter, so at a "." try every child
# T: O(len) without dots, up to O(26^dots * len) with them
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end = True

    def search(self, word):
        # does word[i:] match a path below node
        def dfs(node, i):
            if i == len(word):
                return node.end
            if word[i] == ".":
                for child in node.children.values():
                    if dfs(child, i + 1):
                        return True
                return False
            if word[i] not in node.children:
                return False
            return dfs(node.children[word[i]], i + 1)

        return dfs(self.root, 0)


# ==================== follow-up 2 ====================
# find words on a grid (LC 212) -> trie of the words + grid DFS

# LC 212: the words of `words` that can be traced on the board (4 directions, each
# cell once per word). One trie of all words; each DFS walks the trie as it moves, and
# stops as soon as the path is no word's prefix. T: O(R * C * 4^L), L = longest word
def find_words(board, words):
    trie = Trie()
    for w in words:
        trie.insert(w)
    rows = len(board)
    cols = len(board[0])
    found = []

    def dfs(r, c, node, prefix):
        ch = board[r][c]
        if ch not in node.children:
            return
        node = node.children[ch]
        prefix += ch
        if node.end:
            found.append(prefix)
            # report each word once
            node.end = False
        # "#" marks the cell as used on this path
        board[r][c] = "#"
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, node, prefix)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root, "")
    return found


# ==================== follow-up 3 ====================
# count words with a prefix -> a counter on each node, += 1 on insert

class CountNode:
    def __init__(self):
        self.children = {}
        # num of inserted words whose path passes through this node
        self.count = 0


# count_prefix(p) = num of inserted words starting with p; T: O(len) per call
class CountTrie:
    def __init__(self):
        self.root = CountNode()

    def insert(self, word):
        node = self.root
        node.count += 1
        for c in word:
            if c not in node.children:
                node.children[c] = CountNode()
            node = node.children[c]
            node.count += 1

    def count_prefix(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children:
                return 0
            node = node.children[c]
        return node.count


# ==================== follow-up 5 ====================
# delete a word -> unset end, drop the nodes left with no child and no end

class DeletableTrie(Trie):
    # a word that was never inserted changes nothing. T: O(len)
    def delete(self, word):
        # walks word[i:] below node; True if node can now be dropped
        def dfs(node, i):
            if i == len(word):
                if not node.end:
                    return False
                node.end = False
                return not node.children
            c = word[i]
            if c not in node.children:
                return False
            if not dfs(node.children[c], i + 1):
                return False
            del node.children[c]
            return not node.children and not node.end

        dfs(self.root, 0)


# ==================== follow-up 6 ====================
# words with a prefix (autocomplete) -> walk to the prefix node, DFS below it

# every inserted word that starts with prefix, in alphabetical order
def words_with_prefix(trie, prefix):
    start = trie.walk(prefix)
    if start is None:
        return []
    out = []

    def dfs(node, word):
        if node.end:
            out.append(word)
        for c in sorted(node.children):
            dfs(node.children[c], word + c)

    dfs(start, prefix)
    return out


# ==================== tests ====================


def main():
    trie = Trie()
    print("empty-trie", trie.search("a"), trie.startsWith("a"))
    trie.insert("apple")
    print("exact-word", trie.search("apple"))
    print("prefix-not-a-word", trie.search("app"))
    print("starts-with-prefix", trie.startsWith("app"))
    print("starts-with-whole-word", trie.startsWith("apple"))
    print("longer-than-word", trie.search("apples"), trie.startsWith("apples"))
    print("other-branch", trie.startsWith("b"))
    trie.insert("app")
    print("prefix-added-as-word", trie.search("app"))


main()

# follow-up:
# 1. "." wildcard (LC 211) -> at a ".", DFS into every child
# 2. find words on a grid (LC 212) -> trie of the words + grid DFS
# 3. count words with a prefix -> a counter on each node, += 1 on insert
# 4. fixed alphabet -> children as a list of 26, idx ord(c) - ord("a")
# 5. delete a word -> unset end, drop the nodes left with no child and no end
# 6. words with a prefix (autocomplete) -> walk to the prefix node, DFS below it
