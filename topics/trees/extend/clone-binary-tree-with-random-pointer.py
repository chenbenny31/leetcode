# problem:
# LC 1485 Clone Binary Tree With Random Pointer
# Deep copy a tree including arbitrary random pointers

# clarify:
# random -> may be None or point anywhere in the tree

# design:
# allocate each copy first, then wire all references using identity


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        self.random = None


# T: O(n), S: O(n)
def copy_random_binary_tree(root):
    if not root:
        return None
    copies = {}
    stack = [root]
    while stack:
        cur = stack.pop()
        if cur:
            copies[cur] = TreeNode(cur.val)
            stack.extend([cur.left, cur.right])
    for cur, clone in copies.items():
        clone.left = copies.get(cur.left)
        clone.right = copies.get(cur.right)
        clone.random = copies.get(cur.random)
    return copies[root]


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(1)
    r.random = r
    c = copy_random_binary_tree(r)
    test("copy", c is not r and c.random is c, True)
    test("empty", copy_random_binary_tree(None) is None, True)


main()


# follow-up:
# 1. graph input -> traverse unseen random targets too
# 2. related problem -> linked-list/must/copy-random-list.py
