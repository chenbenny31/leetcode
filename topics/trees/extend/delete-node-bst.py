# problem:
# LC 450 Delete Node in a BST (Medium)
# delete the node with the given key from a BST, if present, and return the root

# clarify:
# key missing -> tree unchanged
# root None -> return None
# values -> assumed unique

# design:
# successor copy
# 0 / 1 child: return the other; 2: copy the successor


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 450: returns the new root of the subtree
# T: O(h), S: O(h)
def delete_node(root, key):
    if root is None:
        return None
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # two children: take the next value up, then delete it on the right side
        nxt = root.right
        while nxt.left:
            nxt = nxt.left
        root.val = nxt.val
        root.right = delete_node(root.right, nxt.val)
    return root


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    root = delete_node(root, 1)
    test("leaf", root.left is None and root.right.val == 3, True)
    test("one-child", delete_node(root, 2).val, 3)
    root = TreeNode(2, TreeNode(1), TreeNode(4, TreeNode(3)))
    root = delete_node(root, 2)
    test("two-children", root.val, 3)
    test("absent", delete_node(root, 7).right.val, 4)
    left_only = TreeNode(2, TreeNode(1))
    test("left", delete_node(left_only, 2).val, 1)


main()


# follow-up:
# 1. duplicate keys -> keep a multiplicity at each node
# 2. related problem -> trees/must/validate-bst.py
