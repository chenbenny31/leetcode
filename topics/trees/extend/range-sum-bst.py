# problem:
# LC 938 Range Sum of BST (Easy)
# sum the values of the BST nodes in the inclusive range [low, high]

# clarify:
# root None -> 0
# bounds -> both inclusive
# no node in range -> 0

# design:
# pruned DFS
# BST order: below low only the right side matters, above high only the left


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def range_sum_bst(root, low, high):
    stack = [root]
    total = 0
    while stack:
        node = stack.pop()
        if not node:
            continue
        if low <= node.val <= high:
            total += node.val
        if node.val > low:
            stack.append(node.left)
        if node.val < high:
            stack.append(node.right)
    return total


def test(label, root, low, high, want):
    ok = range_sum_bst(root, low, high) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    test("range", root, 2, 3, 5)
    test("empty", None, 1, 2, 0)


main()


# follow-up:
# 1. repeated queries -> inorder prefix sums and binary search
# 2. duplicates -> include equality in branch pruning
