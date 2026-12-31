# problem:
# LC 106 Construct Binary Tree from Inorder and Postorder Traversal
# Build a tree from its inorder and postorder sequences

# clarify:
# values -> distinct

# design:
# roots from the back of postorder, right before left


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = build_tree_post([1, 2], [1, 2])
    test("tree", r.val == 2 and r.left.val == 1, True)
    test("single", build_tree_post([9], [9]).val, 9)


main()


# follow-up:
# 1. preorder input -> take the root first then build left before right
# 2. related problem -> trees/must/build-tree-pre-in.py
