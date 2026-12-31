# problem:
# LC 116 Populating Next Right Pointers in Each Node (Medium)
# in a perfect binary tree, set each node's next to its right neighbor on its level

# clarify:
# root None -> return None
# last node of a level -> next stays None
# tree shape -> assumed perfect, the code relies on both children existing
# initial next -> assumed None

# design:
# walk wired levels
# walk a wired level by its next chain and wire the level below


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = None


# T: O(n), S: O(1)
def connect(root):
    first = root
    while first and first.left:
        cur = first
        while cur:
            cur.left.next = cur.right
            if cur.next:
                cur.right.next = cur.next.left
            cur = cur.next
        first = first.left
    return root


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    connect(root)
    test("siblings", root.left.next is root.right and root.right.next is None, True)
    test("empty", connect(None) is None, True)
    root.left.right = TreeNode(4)
    root.left.left = TreeNode(5)
    root.right.left = TreeNode(6)
    root.right.right = TreeNode(7)
    connect(root)
    test("cross", root.left.right.next is root.right.left, True)


main()


# follow-up:
# 1. O(1) extra space -> already met: the next chain of the level above replaces a queue
# 2. sparse tree -> chain children behind a dummy node
# 3. level output -> walk each next chain from its leftmost node
