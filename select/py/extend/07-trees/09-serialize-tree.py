# LC 297 Serialize and Deserialize Binary Tree (Hard) — preorder + null markers
# design a Codec that turns a binary tree into a str and rebuilds the same tree from it
#
# clarify:
# format -> our choice, only the round trip matters
# vals -> may be negative and have several digits
# empty tree -> "#"
# deep tree -> recursion O(h); say sys.setrecursionlimit for long chains

from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: preorder, comma-separated, "#" for null: the null markers fix the shape, so
# one traversal is enough, e.g. "1,#,2,#,#"
# T: O(n), S: O(n) for both directions
class Codec:
    def serialize(self, root):
        tokens = []

        def write(node):
            if not node:
                tokens.append("#")
                return
            tokens.append(str(node.val))
            write(node.left)
            write(node.right)

        write(root)
        return ",".join(tokens)

    def deserialize(self, data):
        # preorder tokens, "#" for null
        tokens = data.split(",")
        pos = 0

        # pos is shared: each call consumes exactly its own subtree's tokens
        def dfs():
            nonlocal pos
            tok = tokens[pos]
            pos += 1
            if tok == "#":
                return None
            node = TreeNode(int(tok))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


# ==================== follow-up 1 ====================
# BST only (LC 449) -> preorder without "#", rebuild with (lo, hi) bounds

# vals distinct. T: O(n), S: O(n)
class BSTCodec:
    def serialize(self, root):
        tokens = []

        def write(node):
            if not node:
                return
            tokens.append(str(node.val))
            write(node.left)
            write(node.right)

        write(root)
        return ",".join(tokens)

    def deserialize(self, data):
        if data == "":
            return None
        vals = []
        for tok in data.split(","):
            vals.append(int(tok))
        pos = 0

        def dfs(lo, hi):
            nonlocal pos
            if pos == len(vals) or vals[pos] < lo or vals[pos] > hi:
                return None
            node = TreeNode(vals[pos])
            pos += 1
            node.left = dfs(lo, node.val)
            node.right = dfs(node.val, hi)
            return node

        return dfs(float("-inf"), float("inf"))


# ==================== follow-up 2 ====================
# level-order format -> BFS, "#" for null children; read two tokens per popped node

# T: O(n), S: O(n)
class LevelCodec:
    def serialize(self, root):
        tokens = []
        q = deque([root])
        while q:
            node = q.popleft()
            if not node:
                tokens.append("#")
                continue
            tokens.append(str(node.val))
            q.append(node.left)
            q.append(node.right)
        return ",".join(tokens)

    def deserialize(self, data):
        tokens = data.split(",")
        if tokens[0] == "#":
            return None
        root = TreeNode(int(tokens[0]))
        q = deque([root])
        pos = 1
        while q:
            node = q.popleft()
            if tokens[pos] != "#":
                node.left = TreeNode(int(tokens[pos]))
                q.append(node.left)
            if tokens[pos + 1] != "#":
                node.right = TreeNode(int(tokens[pos + 1]))
                q.append(node.right)
            pos += 2
        return root


# ==================== follow-up 3 ====================
# n-ary tree (LC 428) -> preorder of "val,num of children", no null markers

class NaryNode:
    def __init__(self, val, children=None):
        self.val = val
        self.children = []
        if children:
            self.children = children


# T: O(n), S: O(n)
class NaryCodec:
    def serialize(self, root):
        tokens = []

        def write(node):
            tokens.append(str(node.val))
            tokens.append(str(len(node.children)))
            for child in node.children:
                write(child)

        if root:
            write(root)
        return ",".join(tokens)

    def deserialize(self, data):
        if data == "":
            return None
        tokens = data.split(",")
        pos = 0

        def dfs():
            nonlocal pos
            node = NaryNode(int(tokens[pos]))
            num_children = int(tokens[pos + 1])
            pos += 2
            for _ in range(num_children):
                node.children.append(dfs())
            return node

        return dfs()


# ==================== tests ====================


def test(label, root, want):
    codec = Codec()
    copy = codec.deserialize(want)
    ok = codec.serialize(root) == want and codec.serialize(copy) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("full", TreeNode(1, TreeNode(2), TreeNode(3)), "1,2,#,#,3,#,#")
    test("right-chain", TreeNode(1, None, TreeNode(2)), "1,#,2,#,#")
    negative = TreeNode(0, TreeNode(-4), TreeNode(120))
    test("negative-multi-digit", negative, "0,-4,#,#,120,#,#")
    test("empty", None, "#")


main()

# follow-up:
# 1. BST only (LC 449) -> preorder without "#", rebuild with (lo, hi) bounds
# 2. level-order format -> BFS, "#" for null children; read two tokens per popped node
# 3. n-ary tree (LC 428) -> preorder of "val,num of children", no null markers
