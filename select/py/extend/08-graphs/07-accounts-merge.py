# LC 721 Accounts Merge (Medium) — union-find over accounts sharing an email
# accounts[i] = [name, emails...]; two accounts sharing an email = one person;
# return each person as [name, sorted distinct emails...], any order
#
# clarify:
# same name, no shared email -> stay apart
# email twice in one account -> dedup by the owner dict
# every account has an email -> assume yes
# output order -> people any order, emails sorted
# sizes -> ~1e3 accounts x 10 emails

from collections import defaultdict, deque


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


# union by size; False if already one group
def unite(parent, size, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)
    if root_a == root_b:
        return False
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True


# core idea: the first account listing an email owns it; a later one is united with the
# owner; then each distinct email goes to its owner's root
# T: O(E log E), S: O(E), E = total emails; the sort dominates
def accounts_merge(accounts):
    n = len(accounts)
    # parent[i] = parent account of i
    parent = []
    for i in range(n):
        parent.append(i)
    # size[root] = num of accounts in that root's group
    size = [1] * n
    # email -> first account that listed it
    owner = {}
    for i in range(n):
        for j in range(1, len(accounts[i])):
            email = accounts[i][j]
            if email not in owner:
                owner[email] = i
                continue
            # link the roots: account i may already hang under another root
            unite(parent, size, i, owner[email])
    # root account -> its distinct emails
    groups = defaultdict(list)
    for email, account_id in owner.items():
        groups[find(parent, account_id)].append(email)
    result = []
    for root, emails in groups.items():
        emails.sort()
        merged = [accounts[root][0]]
        for email in emails:
            merged.append(email)
        result.append(merged)
    return result


# ==================== follow-up 1 ====================
# DFS instead of union-find -> link each email to the first email, DFS per email

# T: O(E log E), S: O(E)
def accounts_merge_dfs(accounts):
    # graph[email] = emails that appear in one account with it
    graph = defaultdict(list)
    name_of = {}
    for account in accounts:
        first = account[1]
        for j in range(1, len(account)):
            email = account[j]
            name_of[email] = account[0]
            graph[first].append(email)
            graph[email].append(first)
    seen = set()
    result = []
    for start in name_of:
        if start in seen:
            continue
        seen.add(start)
        emails = []
        stk = [start]
        while stk:
            cur = stk.pop()
            emails.append(cur)
            for nxt in graph[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stk.append(nxt)
        emails.sort()
        merged = [name_of[start]]
        for email in emails:
            merged.append(email)
        result.append(merged)
    return result


# ==================== follow-up 3 ====================
# earliest moment all friends (LC 1101) -> sort logs by time, union until one group

# logs = [time, a, b], people 0..n-1; -1 if never. T: O(m log m), S: O(n)
def earliest_all_friends(logs, n):
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    groups = n
    for time, a, b in sorted(logs):
        if unite(parent, size, a, b):
            groups -= 1
            if groups == 1:
                return time
    return -1


# ==================== follow-up 4 ====================
# every pair within k hops -> binary search on the log prefix; BFS from each node

# True if every node reaches all n nodes in at most k hops
def all_within_hops(logs, n, k):
    graph = defaultdict(list)
    for time, a, b in logs:
        graph[a].append(b)
        graph[b].append(a)
    for start in range(n):
        seen = {start}
        q = deque([start])
        for _ in range(k):
            for _ in range(len(q)):
                cur = q.popleft()
                for nxt in graph[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
        if len(seen) < n:
            return False
    return True


# more edges only shorten paths, so the answer is monotone; -1 if never
# T: O(log m * n * (n + m)), S: O(n + m)
def earliest_within_hops(logs, n, k):
    ordered = sorted(logs)
    # lo = smallest num of logs that works
    lo = 1
    hi = len(ordered) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        prefix = []
        for i in range(mid):
            prefix.append(ordered[i])
        if not all_within_hops(prefix, n, k):
            lo = mid + 1
        else:
            hi = mid
    if lo > len(ordered):
        return -1
    return ordered[lo - 1][0]


# ==================== follow-up 5 ====================
# point clusters within dist d -> union pairs with dist^2 <= d * d; grid buckets

# num of clusters; int points, d >= 1. C++ must floor negative coordinates by hand
# T: O(n) for spread-out points, O(n^2) if all share a few cells; S: O(n)
def count_clusters(points, d):
    n = len(points)
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    clusters = n
    # cell (x // d, y // d) -> points already placed in it
    cells = defaultdict(list)
    for i in range(n):
        x, y = points[i]
        cell_x = x // d
        cell_y = y // d
        # a point within d sits in one of the 9 cells around
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                for j in cells.get((cell_x + dx, cell_y + dy), []):
                    gap_x = x - points[j][0]
                    gap_y = y - points[j][1]
                    if gap_x * gap_x + gap_y * gap_y <= d * d:
                        if unite(parent, size, i, j):
                            clusters -= 1
        cells[(cell_x, cell_y)].append(i)
    return clusters


# ==================== follow-up 6 ====================
# make the network connected (LC 1319) -> < n - 1 cables = -1, else components - 1

# T: O(n + m * alpha), S: O(n)
def make_connected(n, connections):
    if len(connections) < n - 1:
        return -1
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    components = n
    for a, b in connections:
        if unite(parent, size, a, b):
            components -= 1
    return components - 1


# ==================== follow-up 7 ====================
# dynamic friendship -> adds: online union-find; removals: replay in reverse

# removals only: events = ("remove" or "query", a, b), edges = friendships at the start
# returns the query answers in order. T: O((n + m + q) * alpha), S: O(n + m)
def connected_after_removals(n, edges, events):
    removed = set()
    for kind, a, b in events:
        if kind == "remove":
            removed.add((min(a, b), max(a, b)))
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    # the graph as it is after the last event
    for a, b in edges:
        if (min(a, b), max(a, b)) not in removed:
            unite(parent, size, a, b)
    answers = []
    # backwards, a removal is an add; each friendship is removed at most once
    for i in range(len(events) - 1, -1, -1):
        kind, a, b = events[i]
        if kind == "remove":
            unite(parent, size, a, b)
        else:
            answers.append(find(parent, a) == find(parent, b))
    answers.reverse()
    return answers


# ==================== follow-up 8 ====================
# redundant connection (LC 684) -> union edges in order; first edge inside one root

# nodes 1..n. T: O(n * alpha), S: O(n)
def find_redundant_connection(edges):
    n = len(edges)
    parent = []
    for i in range(n + 1):
        parent.append(i)
    size = [1] * (n + 1)
    for a, b in edges:
        if not unite(parent, size, a, b):
            return [a, b]
    return []


# ==================== follow-up 9 ====================
# graph valid tree (LC 261) -> exactly n - 1 edges and no edge inside one component

# T: O(n * alpha), S: O(n)
def valid_tree(n, edges):
    if len(edges) != n - 1:
        return False
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    for a, b in edges:
        if not unite(parent, size, a, b):
            return False
    return True


# ==================== tests ====================


# people come in any order, so compare sorted
def test(label, accounts, want):
    ok = sorted(accounts_merge(accounts)) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain",
         [["Ann", "a@x", "b@x"], ["Ann", "c@x"], ["Ann", "b@x", "c@x"]],
         [["Ann", "a@x", "b@x", "c@x"]])
    test("same-name-apart",
         [["Bob", "b1@x"], ["Bob", "b2@x"]],
         [["Bob", "b1@x"], ["Bob", "b2@x"]])
    test("dup-email", [["Cy", "c@x", "c@x"]], [["Cy", "c@x"]])
    test("two-people",
         [["Ann", "a@x"], ["Bob", "b@x"], ["Ann", "c@x", "a@x"]],
         [["Ann", "a@x", "c@x"], ["Bob", "b@x"]])


main()

# follow-up:
# 1. DFS instead of union-find -> link each email to the first email, DFS per email
# 2. why union by size -> halving alone is O(log n) amortized; with size ~O(1)
# 3. earliest moment all friends (LC 1101) -> sort logs by time, union until one group
# 4. every pair within k hops -> binary search on the log prefix; BFS from each node
# 5. point clusters within dist d -> union pairs with dist^2 <= d * d; grid buckets
# 6. make the network connected (LC 1319) -> < n - 1 cables = -1, else components - 1
# 7. dynamic friendship -> adds: online union-find; removals: replay in reverse
# 8. redundant connection (LC 684) -> union edges in order; first edge inside one root
# 9. graph valid tree (LC 261) -> exactly n - 1 edges and no edge inside one component
