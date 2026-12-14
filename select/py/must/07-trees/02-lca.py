# LC 236 Lowest Common Ancestor of a Binary Tree (Medium) — post-order
# p and q are nodes of the tree; return their lowest common ancestor (a node may be an
# ancestor of itself)
#
# clarify:
# both p and q are in the tree -> LC guarantees it
# p is an ancestor of q -> the answer is p


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: return p or q when met; a node whose left and right both return something
# is the LCA; otherwise pass up whichever side found something
# T: O(n), S: O(h)
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    if left:
        return left
    return right


# ==================== follow-up 1 ====================
# BST (LC 235) -> walk down: both smaller go left, both larger go right, else here

# LC 235: in a BST the values tell which side p and q are on; T: O(h), S: O(1)
def lca_bst(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left
        elif p.val > node.val and q.val > node.val:
            node = node.right
        else:
            # p and q split here, or one of them is this node
            return node
    return None


# ==================== follow-up 2 ====================
# parent pointers (LC 1650) -> two pointers up; at the root jump to the other node

# LC 1650: every node has .parent (None at the root), and the root is not given.
# a walks p -> root then q -> ...; b walks q -> root then p -> ... Both walk
# depth(p) + depth(q) steps, so they meet at the LCA. T: O(h), S: O(1)
def lca_parent(p, q):
    a = p
    b = q
    while a is not b:
        if a.parent:
            a = a.parent
        else:
            a = q
        if b.parent:
            b = b.parent
        else:
            b = p
    return a


# ==================== follow-up 3 ====================
# p or q may be missing -> count found nodes; return the LCA only if both were found

# p or q may be missing (p is not q): None unless both are in the tree
# T: O(n), S: O(h)
def lca_maybe_missing(root, p, q):
    # num of p and q met so far
    found = 0

    # the same post-order, but it never stops at p or q, so every node is visited
    def dfs(node):
        nonlocal found
        if node is None:
            return None
        left = dfs(node.left)
        right = dfs(node.right)
        if node is p or node is q:
            found += 1
            return node
        if left and right:
            return node
        if left:
            return left
        return right

    answer = dfs(root)
    if found == 2:
        return answer
    return None


# ==================== follow-up 4 ====================
# k nodes (LC 1676) -> the same post-order, stop at any node of a set

# LC 1676: LCA of all the nodes in targets, all in the tree. T: O(n), S: O(h + k)
def lca_many(root, targets):
    wanted = set(targets)

    def dfs(node):
        if node is None or node in wanted:
            return node
        left = dfs(node.left)
        right = dfs(node.right)
        if left and right:
            return node
        if left:
            return left
        return right

    return dfs(root)


# ==================== tests ====================


def test(label, root, p, q, want):
    ok = lowest_common_ancestor(root, p, q) is want
    print(label, "PASS" if ok else "FAIL")


def main():
    n6 = TreeNode(6)
    n2 = TreeNode(2)
    n0 = TreeNode(0)
    n8 = TreeNode(8)
    n5 = TreeNode(5, n6, n2)
    n1 = TreeNode(1, n0, n8)
    root = TreeNode(3, n5, n1)
    test("different-sides", root, n5, n1, root)
    test("same-side", root, n6, n2, n5)
    test("ancestor-is-p", root, n5, n6, n5)
    test("root-and-leaf", root, root, n8, root)
    test("same-node", root, n6, n6, n6)


main()

# follow-up:
# 1. BST (LC 235) -> walk down: both smaller go left, both larger go right, else here
# 2. parent pointers (LC 1650) -> two pointers up; at the root jump to the other node
# 3. p or q may be missing -> count found nodes; return the LCA only if both were found
# 4. k nodes (LC 1676) -> the same post-order, stop at any node of a set
# 5. many queries on one tree -> binary lifting: up[j][v] = 2^j-th ancestor
