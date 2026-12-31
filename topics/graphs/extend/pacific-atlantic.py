# problem:
# LC 417 Pacific Atlantic Water Flow (Medium)
# water flows to equal-or-lower 4-neighbors; return all cells that reach both the
# Pacific (top, left) and the Atlantic (bottom, right)

# clarify:
# equal height -> water flows
# top-right / bottom-left corner -> touches both oceans
# output order -> row-major
# empty grid -> not expected (LC: m, n >= 1)

# design:
# BFS from each ocean
# flood uphill from each ocean's edge; keep both


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# the cells reached by walking uphill (or level) from the start cells
def flood_uphill(heights, starts):
    m = len(heights)
    n = len(heights[0])
    seen = set(starts)
    q = deque(starts)
    while q:
        cr, cc = q.popleft()
        for dr, dc in DIRS:
            nr = cr + dr
            nc = cc + dc
            if not (0 <= nr < m and 0 <= nc < n):
                continue
            if (nr, nc) not in seen and heights[nr][nc] >= heights[cr][cc]:
                seen.add((nr, nc))
                q.append((nr, nc))
    return seen


# LC 417: cells whose water reaches both oceans; Pacific = top and left edges,
# Atlantic = bottom and right edges
# T: O(R * C), S: O(R * C)
def pacific_atlantic(heights):
    m = len(heights)
    n = len(heights[0])
    pacific = []
    atlantic = []
    for r in range(m):
        pacific.append((r, 0))
        atlantic.append((r, n - 1))
    for c in range(n):
        pacific.append((0, c))
        atlantic.append((m - 1, c))
    from_pacific = flood_uphill(heights, pacific)
    from_atlantic = flood_uphill(heights, atlantic)
    out = []
    for r in range(m):
        for c in range(n):
            if (r, c) in from_pacific and (r, c) in from_atlantic:
                out.append([r, c])
    return out


def test(label, heights, want):
    got = pacific_atlantic(heights)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", [[5]], [[0, 0]])
    test("slope", [[1, 2], [4, 3]], [[0, 1], [1, 0], [1, 1]])
    test(
        "valley",
        [[5, 5, 5], [5, 1, 5], [5, 5, 5]],
        [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]]
    )


main()


# follow-up:
# 1. more oceans -> propagate reachability bits per cell
# 2. related problem -> graphs/must/number-of-islands.py
