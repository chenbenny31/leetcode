# 30 · Add and Search Words (LC 211, Medium) — Trie
# Adapted from select/py/extend/15-trie/02-add-search-word.py
# addWord(word); search(word) where '.' matches any one letter
#
# clarify:
# chars -> lowercase letters ('.' in queries only)
# '.' -> exactly one letter
# a prefix of an added word -> not a match


class TrieNode:
    def __init__(self):
        # children[c] = the node one char c further (C++: array of 26)
        self.children = {}
        # A complete word can also be a prefix of another word.
        self.end = False


# T: O(L) per literal word, O(nodes) worst case with dots, S: O(nodes)
# core idea: follow one trie edge per letter and try every child for '.'.
class WordDictionary:
    def __init__(self):
        # node for the empty prefix
        self.root = TrieNode()

    def addWord(self, word):
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.end = True

    def search(self, word):
        # Match one letter per edge. Only a complete word can end the search.
        def dfs(node, i):
            if i == len(word):
                return node.end

            ch = word[i]
            if ch != ".":
                child = node.children.get(ch)
                if child is None:
                    return False
                return dfs(child, i + 1)

            # A dot consumes exactly one edge on each branch.
            for child in node.children.values():
                if dfs(child, i + 1):
                    return True
            return False

        return dfs(self.root, 0)


# ==================== tests ====================


def test(label, words, query, want):
    print(label, "PASS" if words.search(query) == want else "FAIL")


def main():
    words = WordDictionary()
    test("empty", words, ".", False)
    words.addWord("cat")
    words.addWord("car")
    words.addWord("dog")
    test("exact", words, "dog", True)
    test("middle-dot", words, "c.r", True)
    test("all-dots", words, "...", True)
    test("dot-miss", words, "d.t", False)
    test("prefix-only", words, "ca", False)
    test("wildcard-branches", words, ".og", True)


main()

# follow-up:
# 1. Bound the search when many characters are wildcards.
