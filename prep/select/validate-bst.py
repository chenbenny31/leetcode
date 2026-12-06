"""
return true if valid BST (node's val > all in left-sub and < all in right-sub)

clarify:
    dup -> invalid
    empty -> valid
"""

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# return True if all nodes of sub-tree strictly inside (lo, hi)
def within(node, lo, hi):
    if not node:
        return True
    if node.val <= lo or node.val >= hi:
        return False
    return within(node.left, lo, node.val) and within(node.right, node.val, hi)

# each node lie strictly inside its bounds set by ancestors
# T: O(n), S: O(h)
def is_valid_bst(root):
    return within(root, float("-inf"), float("inf"))

def test(label, root, want):
    ok = is_valid_bst(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", None, True)
    test("one", TreeNode(1), True)
    test("valid", TreeNode(2, TreeNode(1), TreeNode(3)), True)
    test("left-too-big", TreeNode(2, TreeNode(3)), False)
    test("duplicate", TreeNode(2, TreeNode(2)), False)
    right = TreeNode(6, TreeNode(3), TreeNode(7))
    test("deep-violation", TreeNode(5, TreeNode(4), right), False)
    test("deep-valid", TreeNode(5, TreeNode(3, None, TreeNode(4)), TreeNode(7)), True)

main()

# inorder -> iter inorder walk comp with prev
# kth-smallest -> inorder stop at k-th node

def push_left(stk, node):
    while node:
        stk.append(node)
        node = node.left

def is_valid_bst_inorder(root):
    stk = []
    push_left(stk, root)
    prev = None

    while stk:
        cur = stk.pop()
        if prev and prev.val >= cur.val:
            return False
        prev = cur
        push_left(stk, cur.left)
    return True

def kth_smallest(root, k):
    stk = []
    push_left(stk, root)
    while stk:
        cur = stk.pop()
        k -= 1
        if k == 0:
            return cur.val
        push_left(stk, cur.right)
