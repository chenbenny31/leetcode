# problem:
# LC 815 Bus Routes (Hard)
# each bus i loops through routes[i] forever; fewest buses to ride from stop `source`
# to stop `target`, or -1 if impossible

# clarify:
# source = target -> 0, no bus needed
# source != target and one of them on no route -> -1
# answer -> number of buses, not stops
# stop ids -> sparse, up to 1e6 (LC), hence hash maps

# design:
# BFS over buses
# buses are the nodes, a shared stop is an edge; scan each stop once


from collections import defaultdict, deque


# T: O(N), S: O(N) for N = total stops over all routes
def num_buses_to_destination(routes, source, target):
    if source == target:
        return 0
    buses = defaultdict(list)
    for i, route in enumerate(routes):
        for stop in route:
            buses[stop].append(i)
    queue = deque([(source, 0)])
    used = set()
    while queue:
        stop, count = queue.popleft()
        for i in buses.pop(stop, []):
            if i in used:
                continue
            used.add(i)
            for nxt in routes[i]:
                if nxt == target:
                    return count + 1
                queue.append((nxt, count + 1))
    return -1


def test(label, routes, source, target, want):
    got = num_buses_to_destination(routes, source, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("same-stop", [[1, 2]], 1, 1, 0)
    test("direct-shortcut", [[1, 2], [2, 3], [1, 3]], 1, 3, 1)
    test("transfer", [[1, 2], [2, 3]], 1, 3, 2)
    test("unreachable", [[1, 2], [3, 4]], 1, 4, -1)


main()


# follow-up:
# 1. path -> remember previous route and transfer stop
# 2. variable fares -> Dijkstra over routes
