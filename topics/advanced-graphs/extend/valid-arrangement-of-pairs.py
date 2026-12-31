# problem:
# LC 2097 Valid Arrangement of Pairs
# Order directed pairs so each end equals the next start

# clarify:
# input -> admits an Euler trail

# design:
# follow unused directed edges from the Euler start and reverse postorder


from collections import defaultdict


# iterative, since 1e5 pairs is too deep for recursion
# T: O(E), S: O(E)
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


def test(label, pairs, want):
    ok = valid_arrangement(pairs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain", [[2, 3], [1, 2]], [[1, 2], [2, 3]])
    test("cycle", [[1, 2], [2, 1]], [[1, 2], [2, 1]])


main()


# follow-up:
# 1. verify existence -> check degrees and weak connectivity
# 2. related problem -> advanced-graphs/must/reconstruct-itinerary.py
