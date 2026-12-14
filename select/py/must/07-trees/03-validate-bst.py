# LC 98 Validate Binary Search Tree (Medium) — DFS with (lo, hi) bounds
# true if every node is greater than all values in its left subtree and less than all
# values in its right subtree
#
# clarify:
# duplicates -> invalid (strict)
# empty tree -> true
# bound -> the whole subtree, not only the children


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# does every node of the subtree lie strictly inside (lo, hi)
def within(node, lo, hi):
    if node is None:
        return True
    if node.val <= lo or node.val >= hi:
        return False
    return within(node.left, lo, node.val) and within(node.right, node.val, hi)


# core idea: each node must lie strictly inside the bounds its ancestors set
# T: O(n), S: O(h)
def is_valid_bst(root):
    return within(root, float("-inf"), float("inf"))


# ==================== follow-up 1 ====================
# inorder -> an iterative inorder walk must be strictly increasing; compare with prev

# the inorder walk (left, node, right) of a BST is strictly increasing
# T: O(n), S: O(h)
def is_valid_bst_inorder(root):
    stack = []
    node = root
    # value of the node visited just before, None at the start
    prev = None
    while stack or node:
        # go as far left as possible
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if prev is not None and node.val <= prev:
            return False
        prev = node.val
        node = node.right
    return True


# ==================== follow-up 2 ====================
# kth smallest (LC 230) -> inorder, stop at the k-th node

# LC 230: the k-th node of the inorder walk; T: O(h + k), S: O(h)
def kth_smallest(root, k):
    stack = []
    node = root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
    return None


# ==================== follow-up 3 ====================
# two nodes swapped (LC 99) -> inorder, find the two drops, swap their values

# LC 99: two nodes swapped. In the inorder walk a value is bigger than the next one at
# one place (the two are neighbors) or at two; first = the bigger value at the first
# drop, second = the smaller value at the last drop. T: O(n), S: O(h)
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


# ==================== follow-up 4 ====================
# delete a key (LC 450) -> 0 / 1 child: return the other; 2: copy the successor

# LC 450: returns the new root of the subtree. T: O(h), S: O(h)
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


# ==================== tests ====================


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

# follow-up:
# 1. inorder -> an iterative inorder walk must be strictly increasing; compare with prev
# 2. kth smallest (LC 230) -> inorder, stop at the k-th node
# 3. two nodes swapped (LC 99) -> inorder, find the two drops, swap their values
# 4. delete a key (LC 450) -> 0 / 1 child: return the other; 2: copy the successor
# 5. insert (LC 701) -> walk down by comparison, hang the leaf at the empty spot
# 6. largest BST subtree (LC 333) -> post-order returns (is_bst, size, min, max)
