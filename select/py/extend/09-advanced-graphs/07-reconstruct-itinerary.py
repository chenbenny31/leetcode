# LC 332 Reconstruct Itinerary (Hard) — Eulerian path (Hierholzer)
# tickets[i] = [from, to]; return the route from "JFK" using every ticket exactly once;
# several valid routes -> the smallest in lexical order
#
# clarify:
# a valid route always exists -> no existence check
# dup tickets -> ok, each is its own edge
# tie rule -> lexical order
# start -> always "JFK"

from collections import defaultdict


# core idea: Hierholzer: fly the smallest unused ticket; append an airport once it is
# stuck; a dead end is appended first, so it lands last after the reverse
# T: O(E log E), S: O(E)
def find_itinerary(tickets):
    # graph[start] = unused dests, sorted descending (smallest at the back)
    graph = defaultdict(list)
    for start, end in tickets:
        graph[start].append(end)
    for dests in graph.values():
        dests.sort(reverse=True)
    # airports in reverse order of the final route
    route = []

    def dfs(cur):
        dests = graph[cur]
        while dests:
            dfs(dests.pop())
        # post-order: add cur only when it has no unused ticket left
        route.append(cur)

    dfs("JFK")
    route.reverse()
    return route


# ==================== follow-up 2 ====================
# Eulerian path exists? -> in == out, or one out - in == 1 and one in - out == 1
# (with follow-up 3: all edges in one connected component)

# directed edges [a, b]. T: O(V + E), S: O(V + E)
def has_eulerian_path(edges):
    if not edges:
        return True
    # balance[v] = out degree - in degree
    balance = defaultdict(int)
    # neighbors with the direction dropped, for connectivity
    graph = defaultdict(list)
    for a, b in edges:
        balance[a] += 1
        balance[b] -= 1
        graph[a].append(b)
        graph[b].append(a)
    starts = 0
    ends = 0
    for diff in balance.values():
        if diff == 1:
            starts += 1
        elif diff == -1:
            ends += 1
        elif diff != 0:
            return False
    if starts != ends or starts > 1:
        return False
    seen = {edges[0][0]}
    stk = [edges[0][0]]
    while stk:
        cur = stk.pop()
        for nxt in graph[cur]:
            if nxt not in seen:
                seen.add(nxt)
                stk.append(nxt)
    return len(seen) == len(graph)


# ==================== follow-up 4 ====================
# valid arrangement of pairs (LC 2097) -> same walk on ints; start at out - in == 1

# iterative, since 1e5 pairs is too deep for recursion. T: O(E), S: O(E)
def valid_arrangement(pairs):
    graph = defaultdict(list)
    balance = defaultdict(int)
    for a, b in pairs:
        graph[a].append(b)
        balance[a] += 1
        balance[b] -= 1
    # a circuit can start anywhere
    start = pairs[0][0]
    for node, diff in balance.items():
        if diff == 1:
            start = node
    stk = [start]
    route = []
    while stk:
        cur = stk[-1]
        if graph[cur]:
            stk.append(graph[cur].pop())
        else:
            route.append(stk.pop())
    route.reverse()
    result = []
    for i in range(len(route) - 1):
        result.append([route[i], route[i + 1]])
    return result


# ==================== follow-up 5 ====================
# cracking the safe (LC 753) -> nodes = k^(n-1) prefixes, edges = codes; Euler circuit

# shortest str containing every n-digit code over k digits. T: O(n * k^n), S: same
def crack_safe(n, k):
    start = "0" * (n - 1)
    # codes (edges) already used
    seen = set()
    # (node, digit of the edge that led into it)
    stk = [(start, "")]
    # edge digits in post-order
    out = []
    while stk:
        node = stk[-1][0]
        pushed = False
        for d in range(k):
            code = node + str(d)
            if code not in seen:
                seen.add(code)
                nxt = ""
                if n > 1:
                    nxt = code[1:]
                stk.append((nxt, str(d)))
                pushed = True
                break
        if not pushed:
            out.append(stk.pop()[1])
    out.reverse()
    return start + "".join(out)


# ==================== follow-up 6 ====================
# iterative -> stack: top has an unused ticket ? push dest : pop top into route

# T: O(E log E), S: O(E)
def find_itinerary_iterative(tickets):
    graph = defaultdict(list)
    for start, end in tickets:
        graph[start].append(end)
    for dests in graph.values():
        dests.sort(reverse=True)
    stk = ["JFK"]
    route = []
    while stk:
        dests = graph[stk[-1]]
        if dests:
            stk.append(dests.pop())
        else:
            route.append(stk.pop())
    route.reverse()
    return route


# ==================== tests ====================


def test(label, tickets, want):
    ok = find_itinerary(tickets) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("dead-end-last", [["JFK", "BOS"], ["JFK", "SEA"], ["SEA", "JFK"]],
         ["JFK", "SEA", "JFK", "BOS"])
    test("smallest-first",
         [["JFK", "SEA"], ["JFK", "BOS"], ["BOS", "JFK"], ["SEA", "JFK"]],
         ["JFK", "BOS", "JFK", "SEA", "JFK"])
    test("duplicate-tickets", [["JFK", "BOS"], ["BOS", "JFK"], ["JFK", "BOS"]],
         ["JFK", "BOS", "JFK", "BOS"])
    test("single-ticket", [["JFK", "SEA"]], ["JFK", "SEA"])


main()

# follow-up:
# 1. why post-order -> a greedy walk can enter a dead end early; post-order puts it last
# 2. Eulerian path exists? -> in == out, or one out - in == 1 and one in - out == 1
# 3. also needed for existence -> all edges in one connected component
# 4. valid arrangement of pairs (LC 2097) -> same walk on ints; start at out - in == 1
# 5. cracking the safe (LC 753) -> nodes = k^(n-1) prefixes, edges = codes; Euler circuit
# 6. iterative -> stack: top has an unused ticket ? push dest : pop top into route
