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


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    trie = Trie()
    check("empty-trie", not trie.search("a") and not trie.startsWith("a"))
    trie.insert("apple")
    check("exact-word", trie.search("apple"))
    check("prefix-is-not-a-word", not trie.search("app"))
    check("starts-with-prefix", trie.startsWith("app"))
    check("starts-with-whole-word", trie.startsWith("apple"))
    check("longer-than-word", not trie.search("apples") and not trie.startsWith("apples"))
    check("other-branch", not trie.startsWith("b"))
    trie.insert("app")
    check("prefix-added-as-word", trie.search("app"))


main()

# follow-up:
# 1. "." wildcard (LC 211) -> at a ".", DFS into every child
# 2. find words on a grid (LC 212) -> trie of the words + grid DFS
# 3. count words with a prefix -> a counter on each node, += 1 on insert
# 4. fixed alphabet -> children as a list of 26, idx ord(c) - ord("a")
