# problem:
# LC 2385 Amount of Time for Binary Tree to Be Infected
# Count minutes until infection reaches all nodes from a start value

# clarify:
# propagation -> parent and children in one minute

# design:
# traverse parent and child links by BFS and count the final infection layer


from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# minutes until every node is reached from the node with val start
# T: O(n), S: O(n)
def burn_time(root, start):
    graph = defaultdict(list)

    def dfs(node):
        for child in [node.left, node.right]:
            if child:
                graph[node.val].append(child.val)
                graph[child.val].append(node.val)
                dfs(child)

    dfs(root)
    q = deque([start])
    seen = {start}
    minutes = -1
    while q:
        minutes += 1
        for _ in range(len(q)):
            cur = q.popleft()
            for nxt in graph[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
    return minutes


def test(label, root, start, want):
    ok = burn_time(root, start) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2))
    test("child", r, 2, 1)
    test("root", r, 1, 1)


main()


# follow-up:
# 1. several sources -> initialize BFS with all infected nodes
# 2. related problem -> trees/must/nodes-distance-k.py
