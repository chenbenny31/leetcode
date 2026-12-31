# problem:
# LC 449 Serialize and Deserialize BST
# Round-trip a BST using preorder

# clarify:
# keys -> distinct

# design:
# preorder without "#", rebuild with (lo, hi) bounds


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# vals distinct
# T: O(n), S: O(n)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    c = BSTCodec()
    r = TreeNode(2, TreeNode(1))
    test("round-trip", c.deserialize(c.serialize(r)).left.val, 1)
    test("empty", c.deserialize(c.serialize(None)), None)


main()


# follow-up:
# 1. arbitrary tree -> include missing-child markers
# 2. related problem -> trees/must/serialize-tree.py
