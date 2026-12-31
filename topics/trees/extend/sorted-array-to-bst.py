# problem:
# LC 108 Convert Sorted Array to Binary Search Tree (Easy)
# build a height-balanced BST (subtree heights differ by at most 1) from an ascending
# array

# clarify:
# empty nums -> return None
# even len -> the right one of the two middles is the root
# several valid trees -> any balanced one is accepted

# design:
# middle as root
# middle element as root, recurse on both halves


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(log n)
def sorted_array_to_bst(nums):

    def dfs(lo, hi):
        if lo >= hi:
            return None
        mid = (lo + hi) // 2
        return TreeNode(nums[mid], dfs(lo, mid), dfs(mid + 1, hi))
    return dfs(0, len(nums))


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = sorted_array_to_bst([1, 2, 3])
    test("balanced", [root.left.val, root.val, root.right.val], [1, 2, 3])
    test("empty", sorted_array_to_bst([]) is None, True)


main()


# follow-up:
# 1. sorted list -> simulate inorder with a moving list pointer
# 2. all valid trees -> try each root and combine subtrees
