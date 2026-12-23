# problem:
# LC 117 Populating Next Right Pointers in Each Node II (Medium)
# in any binary tree, set each node's next to its right neighbor on its level

# clarify:
# root None -> return None
# last node of a level -> next stays None
# missing children -> skipped, neighbors may have different parents
# initial next -> assumed None

# design:
# dummy-headed chain
# walk a level by next and chain its children behind a dummy head


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = None


# T: O(n), S: O(1)
def connect(root):
    first = root
    while first:
        dummy = TreeNode(0)
        tail = dummy
        cur = first
        while cur:
            for child in (cur.left, cur.right):
                if child:
                    tail.next = child
                    tail = child
            cur = cur.next
        first = dummy.next
    return root


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(5)
    connect(root)
    test("gap", root.left.right.next is root.right.left, True)
    test("empty", connect(None) is None, True)


main()


# follow-up:
# 1. O(1) extra space -> already met: the next chain of the level above replaces a queue
# 2. perfect tree -> connect sibling pairs and cousins directly
# 3. extra space allowed -> BFS by level
