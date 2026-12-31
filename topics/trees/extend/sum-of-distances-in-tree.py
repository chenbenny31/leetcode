# problem:
# LC 834 Sum of Distances in Tree
# Return the sum of distances from each node to all other nodes

# clarify:
# tree -> undirected and unweighted

# design:
# reroot: ans[child] = ans[parent] - size + (n - size)


from collections import defaultdict, deque


# nodes 0..n-1; ans[v] = sum of distances from v to all nodes
# T: O(n), S: O(n)
def sum_of_distances(n, edges):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    # BFS order from 0: every parent comes before its children
    order = [0]
    parent = [-1] * n
    depth = [0] * n
    head = 0
    while head < len(order):
        cur = order[head]
        head += 1
        for nxt in graph[cur]:
            if nxt != parent[cur]:
                parent[nxt] = cur
                depth[nxt] = depth[cur] + 1
                order.append(nxt)
    # size[v] = num of nodes in v's subtree, children added before their parent is read
    size = [1] * n
    for i in range(n - 1, 0, -1):
        size[parent[order[i]]] += size[order[i]]
    ans = [0] * n
    ans[0] = sum(depth)
    for i in range(1, n):
        cur = order[i]
        # size[cur] nodes get 1 closer, the other n - size[cur] get 1 farther
        ans[cur] = ans[parent[cur]] - size[cur] + (n - size[cur])
    return ans


def test(label, n, edges, want):
    ok = sum_of_distances(n, edges) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("tree", 3, [[0, 1], [1, 2]], [3, 2, 3])
    test("single", 1, [], [0])


main()


# follow-up:
# 1. weighted tree -> multiply reroot delta by edge weight
# 2. related problem -> trees/must/diameter-of-binary-tree.py
