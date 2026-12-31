# problem:
# LC 1110 Delete Nodes And Return Forest
# Delete the given values and return the remaining tree roots

# clarify:
# values -> distinct, update pointers in place

# design:
# each surviving child of a deleted node becomes a root


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n)
def del_nodes(root, to_delete):
    deleted = set(to_delete)
    roots = []
    stack = [(root, True)]
    while stack:
        cur, is_root = stack.pop()
        if not cur:
            continue
        remove = cur.val in deleted
        if is_root and not remove:
            roots.append(cur)
        stack.append((cur.left, remove))
        stack.append((cur.right, remove))
        if cur.left and cur.left.val in deleted:
            cur.left = None
        if cur.right and cur.right.val in deleted:
            cur.right = None
    return roots


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2), TreeNode(3))
    roots = del_nodes(r, [1])
    test("forest", sorted([node.val for node in roots]), [2, 3])
    test("empty", del_nodes(None, []), [])
    r = TreeNode(1, TreeNode(2), TreeNode(3))
    test("delete", del_nodes(r, [2, 3]), [r])
    test("children", (r.left, r.right), (None, None))


main()


# follow-up:
# 1. immutable tree -> copy surviving nodes as they are visited
# 2. related problem -> trees/must/lca.py
