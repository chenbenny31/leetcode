# problem:
# LC 2096 Step-By-Step Directions From a Binary Tree Node to Another (Medium)
# return the shortest path from startValue to destValue as 'L', 'R' and 'U' (to the
# parent) moves

# clarify:
# values -> assumed unique
# start or dest missing -> assumed both present
# start is an ancestor of dest -> no 'U' moves
# dest is an ancestor of start -> only 'U' moves

# design:
# walk from both nodes to their LCA using parent links, then reverse descent


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n)
def get_directions(root, start, dest):
    parent = {root.val: (None, "")}
    stack = [root]
    while stack:
        node = stack.pop()
        for child, step in [(node.left, "L"), (node.right, "R")]:
            if child:
                parent[child.val] = (node.val, step)
                stack.append(child)
    up = {}
    while start is not None:
        up[start] = len(up)
        start = parent[start][0]
    down = []
    while dest not in up:
        dest, step = parent[dest]
        down.append(step)
    return "U" * up[dest] + "".join(reversed(down))


def test(label, root, start, dest, want):
    ok = get_directions(root, start, dest) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    test("across", root, 2, 3, 'UR')
    test("up", root, 3, 1, 'U')


main()


# follow-up:
# 1. repeated queries -> preprocess parents and depths
# 2. distance only -> add depths and subtract twice the LCA depth
