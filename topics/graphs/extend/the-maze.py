# problem:
# LC 490 The Maze (Medium)
# a ball rolls until it hits a wall (1) or the border; can it start at `start` and
# stop exactly at `dest`?

# clarify:
# rolling over dest -> does not count, the ball must stop there
# start = dest -> true
# walls -> 1 is a wall, 0 is empty; the border also stops the ball
# blocked direction -> the roll ends on its own cell, already seen

# design:
# BFS over stopping cells
# graph nodes are stopping cells, an edge is one full roll


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(R*C*(R+C)), S: O(R*C)
def has_path(maze, start, destination):
    m = len(maze)
    n = len(maze[0])
    queue = deque([tuple(start)])
    seen = {tuple(start)}
    while queue:
        r, c = queue.popleft()
        if [r, c] == destination:
            return True
        for dr, dc in DIRS:
            x = r
            y = c
            while 0 <= x + dr < m and 0 <= y + dc < n and not maze[x + dr][y + dc]:
                x += dr
                y += dc
            if (x, y) not in seen:
                seen.add((x, y))
                queue.append((x, y))
    return False


def test(label, maze, start, destination, want):
    got = has_path(maze, start, destination)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-rolls", [[0, 0, 0], [1, 1, 0], [0, 0, 0]], [0, 0], [2, 2], True)
    test("passes-through", [[0, 0, 0]], [0, 0], [0, 1], False)
    test("walled-off", [[0, 1, 0]], [0, 0], [0, 2], False)
    test("wall-stops-ball", [[0, 0, 1]], [0, 0], [0, 1], True)


main()


# follow-up:
# 1. shortest distance -> Dijkstra weighted by roll length
# 2. hole -> stop rolling as soon as the ball reaches the hole
