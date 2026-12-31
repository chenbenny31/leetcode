# problem:
# LC 547 Number of Provinces (Medium)
# count the groups of cities that are directly or indirectly connected, given the
# isConnected matrix

# clarify:
# matrix -> n x n, symmetric, diagonal 1
# indirect link -> same province

# design:
# DFS on the adjacency matrix
# each unvisited city starts a province; DFS marks its whole group


# T: O(V^2) over all calls, S: O(V)
def find_circle_num(matrix):
    seen = set()
    count = 0
    for i in range(len(matrix)):
        if i in seen:
            continue
        count += 1
        stack = [i]
        seen.add(i)
        while stack:
            cur = stack.pop()
            for nxt, linked in enumerate(matrix[cur]):
                if linked and nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
    return count


def test(label, matrix, want):
    got = find_circle_num(matrix)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("isolated", [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3)
    test("indirect", [[1, 1, 0], [1, 1, 1], [0, 1, 1]], 1)
    test("pair-and-loner", [[1, 1, 0], [1, 1, 0], [0, 0, 1]], 2)


main()


# follow-up:
# 1. dynamic links -> merge sets with union-find
# 2. sparse graph -> traverse adjacency lists
