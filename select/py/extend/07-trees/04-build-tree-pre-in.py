# LC 105 Construct Binary Tree from Preorder and Inorder Traversal (Medium) — pos dict
# build the tree from its preorder + inorder; return the root
#
# clarify:
# vals distinct -> yes, needed for the val -> pos dict
# arrays describe the same tree -> assume yes
# empty input -> None
# deep tree -> recursion O(h); say sys.setrecursionlimit for long chains

from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: next preorder val = root; its inorder pos splits the range into left / right
# T: O(n), S: O(n)
def build_tree(preorder, inorder):
    # in_pos[val] = position of val in inorder
    in_pos = {}
    for i in range(len(inorder)):
        in_pos[inorder[i]] = i
    # next root in preorder
    pre_pos = 0

    # builds the subtree of inorder[in_left..in_right]
    def dfs(in_left, in_right):
        nonlocal pre_pos
        if in_left > in_right:
            return None
        root = TreeNode(preorder[pre_pos])
        pre_pos += 1
        root_pos = in_pos[root.val]
        # preorder = root, left, right: the left subtree must consume pre_pos first
        root.left = dfs(in_left, root_pos - 1)
        root.right = dfs(root_pos + 1, in_right)
        return root

    return dfs(0, len(inorder) - 1)


# ==================== follow-up 1 ====================
# inorder + postorder (LC 106) -> roots from the back of postorder, right before left

# T: O(n), S: O(n)
def build_tree_post(inorder, postorder):
    in_pos = {}
    for i in range(len(inorder)):
        in_pos[inorder[i]] = i
    post_pos = len(postorder) - 1

    def dfs(in_left, in_right):
        nonlocal post_pos
        if in_left > in_right:
            return None
        root = TreeNode(postorder[post_pos])
        post_pos -= 1
        root_pos = in_pos[root.val]
        # postorder read backwards = root, right, left
        root.right = dfs(root_pos + 1, in_right)
        root.left = dfs(in_left, root_pos - 1)
        return root

    return dfs(0, len(inorder) - 1)


# ==================== follow-up 2 ====================
# preorder + postorder (LC 889) -> not unique; pre[1] = left root, post pos = left size

# a single child is taken as the left one. T: O(n), S: O(n)
def build_tree_pre_post(preorder, postorder):
    post_pos = {}
    for i in range(len(postorder)):
        post_pos[postorder[i]] = i

    # subtree of size nodes: preorder from pre_left, postorder from post_left
    def dfs(pre_left, post_left, size):
        if size == 0:
            return None
        root = TreeNode(preorder[pre_left])
        if size == 1:
            return root
        left_size = post_pos[preorder[pre_left + 1]] - post_left + 1
        root.left = dfs(pre_left + 1, post_left, left_size)
        root.right = dfs(pre_left + 1 + left_size, post_left + left_size,
                         size - 1 - left_size)
        return root

    return dfs(0, 0, len(preorder))


# ==================== follow-up 3 ====================
# BST from preorder only (LC 1008) -> recurse with an upper bound, take val < bound

# T: O(n), S: O(h)
def bst_from_preorder(preorder):
    pos = 0

    def dfs(bound):
        nonlocal pos
        if pos == len(preorder) or preorder[pos] > bound:
            return None
        root = TreeNode(preorder[pos])
        pos += 1
        root.left = dfs(root.val)
        root.right = dfs(bound)
        return root

    # INT_MAX in C++
    return dfs(float("inf"))


# ==================== tests ====================


# level-order vals, -1 for a missing child, trailing -1 dropped
def to_levels(root):
    out = []
    q = deque([root])
    while q:
        cur = q.popleft()
        if not cur:
            out.append(-1)
            continue
        out.append(cur.val)
        q.append(cur.left)
        q.append(cur.right)
    while out and out[-1] == -1:
        out.pop()
    return out


def test(label, preorder, inorder, want):
    ok = to_levels(build_tree(preorder, inorder)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("full", [1, 2, 4, 5, 3], [4, 2, 5, 1, 3], [1, 2, 3, 4, 5])
    test("left-chain", [1, 2, 3], [3, 2, 1], [1, 2, -1, 3])
    test("right-chain", [1, 2, 3], [1, 2, 3], [1, -1, 2, -1, 3])


main()

# follow-up:
# 1. inorder + postorder (LC 106) -> roots from the back of postorder, right before left
# 2. preorder + postorder (LC 889) -> not unique; pre[1] = left root, post pos = left size
# 3. BST from preorder only (LC 1008) -> recurse with an upper bound, take val < bound
# 4. no dict -> linear search for the root in inorder, O(n^2)
# 5. serialize / deserialize (LC 297) -> preorder with null markers; one array is enough
