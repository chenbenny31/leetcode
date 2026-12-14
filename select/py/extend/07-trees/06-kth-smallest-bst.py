# LC 230 Kth Smallest Element in a BST (Medium) — iterative inorder, stop early
# return the k-th smallest val (1-indexed) in a BST
#
# clarify:
# k range -> 1 <= k <= node count
# dup vals -> count each
# tree changes between queries -> follow-up (subtree size)
# height -> balanced O(log n), skewed O(n)


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: BST inorder is ascending -> walk with an explicit stack, return k-th visited
# T: O(h + k), S: O(h)
def kth_smallest(root, k):
    # ancestors whose own val + right subtree are pending
    stk = []
    cur = root
    while cur or stk:
        while cur:
            stk.append(cur)
            cur = cur.left
        cur = stk.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right
    return -1


# ==================== follow-up 1 ====================
# frequent inserts / deletes -> subtree size per node; compare k with left size, O(h)

class SizeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        # num of nodes in this subtree
        self.size = 1


def subtree_size(node):
    if not node:
        return 0
    return node.size


# insert / kth_smallest O(h); delete updates sizes on the way down the same way
class OrderStatisticBST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        node = SizeNode(val)
        if not self.root:
            self.root = node
            return
        cur = self.root
        while True:
            cur.size += 1
            if val < cur.val:
                if not cur.left:
                    cur.left = node
                    return
                cur = cur.left
            else:
                if not cur.right:
                    cur.right = node
                    return
                cur = cur.right

    def kth_smallest(self, k):
        cur = self.root
        while cur:
            left_size = subtree_size(cur.left)
            if k <= left_size:
                cur = cur.left
            elif k == left_size + 1:
                return cur.val
            else:
                k -= left_size + 1
                cur = cur.right
        return -1


# ==================== follow-up 2 ====================
# k-th largest -> mirrored inorder: push the right spine, then step to the left child

# T: O(h + k), S: O(h)
def kth_largest(root, k):
    stk = []
    cur = root
    while cur or stk:
        while cur:
            stk.append(cur)
            cur = cur.right
        cur = stk.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.left
    return -1


# ==================== follow-up 3 ====================
# BST iterator (LC 173) -> same stack: next() pops, pushes right child's left spine

# next O(1) amortized, S: O(h)
class BSTIterator:
    def __init__(self, root):
        self.stk = []
        self.push_left(root)

    def push_left(self, node):
        while node:
            self.stk.append(node)
            node = node.left

    def next(self):
        node = self.stk.pop()
        self.push_left(node.right)
        return node.val

    def hasNext(self):
        return len(self.stk) > 0


# ==================== follow-up 4 ====================
# inorder successor (LC 285) -> walk down, keep the last node we went left at

# T: O(h), S: O(1)
def inorder_successor(root, p):
    successor = None
    cur = root
    while cur:
        if p.val < cur.val:
            successor = cur
            cur = cur.left
        else:
            cur = cur.right
    return successor


# ==================== tests ====================


def test(label, root, k, want):
    ok = kth_smallest(root, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    # 4(2(1, 3), 6)
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6))
    test("smallest", root, 1, 1)
    test("middle", root, 3, 3)
    test("largest", root, 5, 6)


main()

# follow-up:
# 1. frequent inserts / deletes -> subtree size per node; compare k with left size, O(h)
# 2. k-th largest -> mirrored inorder: push the right spine, then step to the left child
# 3. BST iterator (LC 173) -> same stack: next() pops, pushes right child's left spine
# 4. inorder successor (LC 285) -> walk down, keep the last node we went left at
