# problem:
# LC 114 Flatten Binary Tree to Linked List (Medium)
# relink the tree in place into a preorder chain along right pointers

# clarify:
# root None -> nothing to do
# left pointers -> all set to None
# new nodes -> none, the existing ones are relinked

# design:
# push right first so the next pop follows preorder, relink the previous node


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n)
def flatten(root):
    stack = [root]
    prev = None
    while stack:
        node = stack.pop()
        if not node:
            continue
        stack.append(node.right)
        stack.append(node.left)
        if prev:
            prev.left = None
            prev.right = node
        prev = node


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    flatten(root)
    test("preorder", root.right.val == 2 and root.right.right.val == 3, True)
    test("left-cleared", root.left is None and root.right.left is None, True)


main()


# follow-up:
# 1. O(1) extra space -> flattenInPlace: Morris-style relinking, no node vector
# 2. constant space -> attach right subtree to left subtree's rightmost node
# 3. inorder list -> keep previous node during inorder traversal
