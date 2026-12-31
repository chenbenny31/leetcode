# problem:
# LC 889 Construct Binary Tree from Preorder and Postorder Traversal
# Build any tree consistent with both traversals

# clarify:
# unique values -> yes, shape may be ambiguous

# design:
# not unique; pre[1] = left root, post pos = left size


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# a single child is taken as the left one
# T: O(n), S: O(n)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = build_tree_pre_post([1, 2, 3], [2, 3, 1])
    test("tree", r.left.val == 2 and r.right.val == 3, True)
    test("empty", build_tree_pre_post([], []), None)


main()


# follow-up:
# 1. unique reconstruction -> require a full binary tree
# 2. related problem -> trees/must/build-tree-pre-in.py
