# problem:
# LC 1644 Lowest Common Ancestor of a Binary Tree II
# Return the LCA of p and q only if both nodes occur

# clarify:
# membership -> compare node identity

# design:
# build parent links and verify membership before walking ancestors


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n)
def lowest_common_ancestor(root, p, q):
    if not root:
        return None
    parent = {root: None}
    stack = [root]
    while stack:
        cur = stack.pop()
        for child in (cur.left, cur.right):
            if child:
                parent[child] = cur
                stack.append(child)
    if p not in parent or q not in parent:
        return None
    seen = set()
    while p:
        seen.add(p)
        p = parent[p]
    while q not in seen:
        q = parent[q]
    return q


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2))
    test("both", lowest_common_ancestor(r, r, r.left) is r, True)
    test("missing", lowest_common_ancestor(r, r, TreeNode(2)) is None, True)
    test("empty", lowest_common_ancestor(None, r, r.left), None)


main()


# follow-up:
# 1. many queries -> preprocess depths and binary lifting
# 2. related problem -> trees/must/lca.py
