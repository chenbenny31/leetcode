# LC 211 Design Add and Search Words Data Structure (Medium) — trie + DFS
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
        # some added word ends here
        self.end = False


# core idea: trie; search is a DFS where '.' tries every child
# T: add O(L), search O(L) without dots, O(trie size) worst case; S: O(total letters)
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
        # does word from position i match some path below node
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


# ==================== follow-up 1 ====================
# '*' = any sequence -> skip '*', or let a child eat a letter; memo on (node, i)

class StarDictionary(WordDictionary):
    def search(self, word):
        # (node, i) pairs already known to fail
        failed = set()

        def dfs(node, i):
            if i == len(word):
                return node.end
            if (node, i) in failed:
                return False
            if word[i] == "*":
                # '*' matches nothing
                if dfs(node, i + 1):
                    return True
                for child in node.children.values():
                    if dfs(child, i):
                        return True
            elif word[i] == ".":
                for child in node.children.values():
                    if dfs(child, i + 1):
                        return True
            elif word[i] in node.children:
                if dfs(node.children[word[i]], i + 1):
                    return True
            failed.add((node, i))
            return False

        return dfs(self.root, 0)


# ==================== follow-up 2 ====================
# many searches of one len -> remember the word lens, skip the trie when none fits

class LengthDictionary(WordDictionary):
    def __init__(self):
        super().__init__()
        # lens of the added words
        self.lens = set()

    def addWord(self, word):
        super().addWord(word)
        self.lens.add(len(word))

    def search(self, word):
        if len(word) not in self.lens:
            return False
        return super().search(word)


# ==================== follow-up 3 ====================
# remove a word -> clear end, drop childless non-end nodes on the way back up

class RemovableDictionary(WordDictionary):
    # True if the word was there
    def removeWord(self, word):
        path = [self.root]
        for ch in word:
            if ch not in path[-1].children:
                return False
            path.append(path[-1].children[ch])
        if not path[-1].end:
            return False
        path[-1].end = False
        for i in range(len(word) - 1, -1, -1):
            node = path[i + 1]
            if node.end or node.children:
                break
            del path[i].children[word[i]]
        return True


# ==================== tests ====================


def main():
    words = WordDictionary()
    words.addWord("cat")
    words.addWord("car")
    words.addWord("dog")
    print("middle-dot-True", words.search("c.r"))
    print("all-dots-True", words.search("..."))
    print("dot-miss-False", words.search("d.t"))
    print("prefix-only-False", words.search("ca"))


main()

# follow-up:
# 1. '*' = any sequence -> skip '*', or let a child eat a letter; memo on (node, i)
# 2. many searches of one len -> remember the word lens, skip the trie when none fits
# 3. remove a word -> clear end, drop childless non-end nodes on the way back up
