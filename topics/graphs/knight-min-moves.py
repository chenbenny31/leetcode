# problem:
# LC 1197 Minimum Knight Moves (Medium)
# fewest knight moves from (0, 0) to (x, y) on an infinite board

# clarify:
# negative target -> mirrored to (|x|, |y|) by symmetry
# target = origin -> 0
# infinite board -> search clipped to 2 cells outside the box
# size -> |x| + |y| <= 300 (LC)

# design:
# bounded BFS
# BFS in [-2, x+2] x [-2, y+2], which a shortest path never has to leave


from collections import deque


DIRS = [(1, 2), (1, -2), (2, 1), (2, -1), (-1, 2), (-1, -2), (-2, 1), (-2, -1)]


# T: O((x+1)(y+1)), S: O((x+1)(y+1)) for absolute coordinates
def min_knight_moves(x, y):
    x = abs(x)
    y = abs(y)
    queue = deque([(0, 0, 0)])
    seen = {(0, 0)}
    while queue:
        r, c, steps = queue.popleft()
        if (r, c) == (x, y):
            return steps
        for dr, dc in DIRS:
            a = r + dr
            b = c + dc
            if -2 <= a <= x + 2 and -2 <= b <= y + 2 and (a, b) not in seen:
                seen.add((a, b))
                queue.append((a, b, steps + 1))


def test(label, x, y, want):
    got = min_knight_moves(x, y)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("origin", 0, 0, 0)
    test("one-move-mirrored", -2, -1, 1)
    test("diagonal-neighbor", 1, 1, 2)
    test("far-diagonal", 5, 5, 4)


main()


# follow-up:
# 1. recover moves -> track predecessors
# 2. large coordinates -> bidirectional BFS
