# LC 399 Evaluate Division (Medium) — weighted graph DFS, multiply along the path
# equations a / b = v; for each query x / y return its value, or -1.0 if it cannot be
# determined (unknown variable or no chain linking x and y)
#
# clarify:
# unknown variable, even x / x -> -1.0
# contradicting equations -> none
# vals -> > 0, so -1.0 is a safe "no answer"
# precision -> doubles, compare with 1e-9

from collections import defaultdict


# core idea: edge num -> den weighs num / den (den -> num the inverse); DFS per query
# T: O(Q * (V + E)), S: O(V + E)
def calc_equation(equations, values, queries):
    # graph[num] = (den, num / den) for every known ratio, both directions
    graph = defaultdict(list)
    for i in range(len(equations)):
        num, den = equations[i]
        graph[num].append((den, values[i]))
        graph[den].append((num, 1.0 / values[i]))

    # cur / target along some path, -1.0 if target is unreachable
    def dfs(cur, target, seen):
        if cur == target:
            return 1.0
        seen.add(cur)
        for nxt, ratio in graph[cur]:
            if nxt in seen:
                continue
            rest = dfs(nxt, target, seen)
            if rest >= 0:
                return ratio * rest
        return -1.0

    result = []
    for num, den in queries:
        # x / x = 1 only for a known x; an unknown variable has no value at all
        if num not in graph or den not in graph:
            result.append(-1.0)
            continue
        # variables visited in this query's DFS
        seen = set()
        result.append(dfs(num, den, seen))
    return result


# ==================== follow-up 1 ====================
# many queries -> weighted union-find, weight[x] = x / parent; same root -> divide

# returns (root, x / root), halving the path
def find(parent, weight, x):
    ratio = 1.0
    while parent[x] != x:
        above = parent[x]
        if parent[above] != above:
            weight[x] *= weight[above]
            parent[x] = parent[above]
        ratio *= weight[x]
        x = parent[x]
    return x, ratio


# records a / b = val
def unite(parent, weight, size, a, b, val):
    root_a, ratio_a = find(parent, weight, a)
    root_b, ratio_b = find(parent, weight, b)
    if root_a == root_b:
        return False
    # root_a / root_b
    link = val * ratio_b / ratio_a
    if size[root_a] < size[root_b]:
        parent[root_a] = root_b
        weight[root_a] = link
        size[root_b] += size[root_a]
    else:
        parent[root_b] = root_a
        weight[root_b] = 1.0 / link
        size[root_a] += size[root_b]
    return True


# T: O((E + Q) * alpha), S: O(V)
def calc_equation_union_find(equations, values, queries):
    parent = {}
    weight = {}
    size = {}
    for i in range(len(equations)):
        for name in equations[i]:
            if name not in parent:
                parent[name] = name
                weight[name] = 1.0
                size[name] = 1
        unite(parent, weight, size, equations[i][0], equations[i][1], values[i])
    result = []
    for num, den in queries:
        if num not in parent or den not in parent:
            result.append(-1.0)
            continue
        root_num, ratio_num = find(parent, weight, num)
        root_den, ratio_den = find(parent, weight, den)
        if root_num != root_den:
            result.append(-1.0)
        else:
            result.append(ratio_num / ratio_den)
    return result


# ==================== follow-up 2 ====================
# dense, fixed variables -> Floyd-Warshall on ratios, O(V^3) then O(1) per query

# S: O(V^2)
def calc_equation_floyd(equations, values, queries):
    # var_id[name] = row / col in ratio
    var_id = {}
    for pair in equations:
        for name in pair:
            if name not in var_id:
                var_id[name] = len(var_id)
    n = len(var_id)
    # ratio[i][j] = var i / var j, -1.0 = unknown
    ratio = []
    for i in range(n):
        ratio.append([-1.0] * n)
        ratio[i][i] = 1.0
    for i in range(len(equations)):
        a = var_id[equations[i][0]]
        b = var_id[equations[i][1]]
        ratio[a][b] = values[i]
        ratio[b][a] = 1.0 / values[i]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if ratio[i][j] < 0 and ratio[i][k] > 0 and ratio[k][j] > 0:
                    ratio[i][j] = ratio[i][k] * ratio[k][j]
    result = []
    for num, den in queries:
        if num not in var_id or den not in var_id:
            result.append(-1.0)
        else:
            result.append(ratio[var_id[num]][var_id[den]])
    return result


# ==================== tests ====================


def test(label, equations, values, queries, want):
    got = calc_equation(equations, values, queries)
    ok = len(got) == len(want)
    if ok:
        for i in range(len(want)):
            if abs(got[i] - want[i]) >= 1e-9:
                ok = False
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain", [["x", "y"], ["y", "z"]], [2.0, 4.0], [["x", "z"], ["z", "x"]],
         [8.0, 0.125])
    test("two-groups", [["x", "y"], ["p", "q"]], [2.0, 5.0], [["x", "q"], ["q", "p"]],
         [-1.0, 0.2])
    test("unknown-var", [["x", "y"]], [3.0], [["x", "x"], ["w", "w"], ["x", "w"]],
         [1.0, -1.0, -1.0])
    test("join-late", [["a", "b"], ["c", "d"], ["b", "d"]], [2.0, 3.0, 5.0],
         [["a", "c"]], [10.0 / 3.0])


main()

# follow-up:
# 1. many queries -> weighted union-find, weight[x] = x / parent; same root -> divide
# 2. dense, fixed variables -> Floyd-Warshall on ratios, O(V^3) then O(1) per query
