# 20 · Next Node in Inorder (ByteDance AI Infra round 1, xhs [15]; Jianzhi Offer 8)
# Each tree node has left, right and parent pointers. Given a node, return the node
# that comes right after it in inorder traversal, or None if it is the last one.
#
# clarify:
# no root given -> use the parent pointers only
# node is the last in inorder -> None
# BST without parent pointers (LC 285) -> follow-up 1, code below
# core idea: has a right child -> leftmost node of the right subtree; else climb until
# we arrive from a left child.


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None


# T: O(height), S: O(1)
def next_inorder(node):
    if node.right:
        cur = node.right
        while cur.left:
            cur = cur.left
        return cur
    cur = node
    while cur.parent and cur.parent.right is cur:
        cur = cur.parent
    return cur.parent


def link(parent, left, right):
    parent.left = left
    parent.right = right
    if left:
        left.parent = parent
    if right:
        right.parent = parent


def test(label, node, want):
    print(label, "PASS" if next_inorder(node) is want else "FAIL")


def main():
    #     2
    #    / \
    #   1   4
    #      /
    #     3
    one = Node(1)
    two = Node(2)
    three = Node(3)
    four = Node(4)
    link(two, one, four)
    link(four, three, None)
    test("leaf-to-parent", one, two)
    test("right-subtree-leftmost", two, three)
    test("left-child-climbs-once", three, four)
    test("last-node", four, None)


main()


# ==================== follow-up 1 ====================
# LC 285: BST, given the root and a node, no parent pointers.


# core idea: walk down from the root; every time we go left, the current node is a
# better candidate. T: O(height), S: O(1)
def bst_successor(root, node):
    best = None
    cur = root
    while cur:
        if node.val < cur.val:
            best = cur
            cur = cur.left
        else:
            cur = cur.right
    return best


# follow-up:
# 1. BST without parent pointers (LC 285) -> walk from root, last left turn (code above)
# 2. predecessor -> mirror: left subtree's rightmost, else climb until from a right child
# 3. iterate the whole tree with O(1) extra space -> call next_inorder from the leftmost
