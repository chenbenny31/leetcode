# problem:
# LC 99 Recover Binary Search Tree
# Restore a BST with two swapped values in place

# clarify:
# keys -> distinct

# design:
# inorder, find the two drops, swap their values


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 99: two nodes swapped. In the inorder walk a value is bigger than the next one at
# one place (the two are neighbors) or at two; first = the bigger value at the first
# drop, second = the smaller value at the last drop
# T: O(n), S: O(h)
def recover_tree(root):
    first = None
    second = None
    prev = None
    stack = []
    node = root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if prev is not None and prev.val > node.val:
            if first is None:
                first = prev
            second = node
        prev = node
        node = node.right
    first.val, second.val = second.val, first.val


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(2, TreeNode(3), TreeNode(1))
    recover_tree(r)
    test("recover", r.left.val == 1 and r.right.val == 3, True)
    r = TreeNode(1, TreeNode(2))
    recover_tree(r)
    test("swapped", (r.val, r.left.val), (2, 1))


main()


# follow-up:
# 1. constant space -> Morris inorder traversal
# 2. related problem -> trees/must/validate-bst.py
