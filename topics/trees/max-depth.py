# problem:
# LC 104 Maximum Depth of Binary Tree (Easy)
# return the num of nodes on the longest root-to-leaf path

# clarify:
# root None -> return 0
# single node -> 1
# depth is counted in -> nodes, not edges
# very deep tree -> recursion depth = h

# design:
# iterative DFS
# track depth with an explicit DFS stack


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def max_depth(root):
    stack = [(root, 1)]
    best = 0
    while stack:
        node, depth = stack.pop()
        if node:
            best = max(best, depth)
            stack.append((node.left, depth + 1))
            stack.append((node.right, depth + 1))
    return best


def test(label, root, want):
    ok = max_depth(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", None, 0)
    test("tree", TreeNode(1, TreeNode(2)), 2)


main()


# follow-up:
# 1. minimum depth -> BFS to first leaf
# 2. diameter -> maximize left height plus right height
