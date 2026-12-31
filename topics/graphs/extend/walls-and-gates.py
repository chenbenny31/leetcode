# problem:
# LC 286 Walls and Gates
# Fill empty rooms with distance to the nearest gate in place

# clarify:
# wall -> -1, gate -> 0, empty -> 2147483647

# design:
# the same multi-source BFS from every gate


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# LC 286: -1 wall, 0 gate, 2^31 - 1 empty room; fill every room with its distance to
# the nearest gate, in place. BFS from all gates at once: a room's first visit is
# from its nearest gate
# T: O(mn), S: O(mn)
def walls_and_gates(rooms):
    if not rooms:
        return
    empty = 2 ** 31 - 1
    m = len(rooms)
    n = len(rooms[0])
    q = deque()
    for r in range(m):
        for c in range(n):
            if rooms[r][c] == 0:
                q.append((r, c))
    while q:
        cr, cc = q.popleft()
        for dr, dc in DIRS:
            nr = cr + dr
            nc = cc + dc
            if 0 <= nr < m and 0 <= nc < n and rooms[nr][nc] == empty:
                rooms[nr][nc] = rooms[cr][cc] + 1
                q.append((nr, nc))


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    rooms = [[0, 2147483647, -1]]
    walls_and_gates(rooms)
    test("gate", rooms, [[0, 1, -1]])
    rooms = [[0, -1, 2147483647]]
    walls_and_gates(rooms)
    test("blocked", rooms, [[0, -1, 2147483647]])
    rooms = []
    walls_and_gates(rooms)
    test("empty", rooms, [])


main()


# follow-up:
# 1. weighted steps -> multi-source Dijkstra
# 2. related problem -> graphs/must/rotting-oranges.py
