# problem:
# LC 173 Binary Search Tree Iterator (Medium)
# iterate a BST in ascending order: next() returns the next smallest value, hasNext()
# says whether one remains

# clarify:
# root None -> hasNext() is false
# next() when nothing is left -> assumed not to happen
# tree changes while iterating -> assumed none

# design:
# stack of the left spine
# push the left spine initially and again for each popped node’s right child


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(1) amortized per call, S: O(h)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    it = BSTIterator(TreeNode(2, TreeNode(1)))
    test("inorder", it.hasNext() and [it.next(), it.next()] == [1, 2], True)
    test("exhausted", it.hasNext(), False)


main()


# follow-up:
# 1. kth smallest -> stop at the kth inorder visit
# 2. O(1) average time, O(h) memory -> already met: only one left spine is stacked
# 3. related problem -> trees/must/kth-smallest-bst.py
