# problem:
# LC 1631 Path With Minimum Effort (Medium)
# path from the top-left to the bottom-right cell that minimizes the largest height
# difference between consecutive cells; return that difference

# clarify:
# moves -> 4 directions
# cost of a path -> its largest abs step, not the sum
# single cell -> 0
# empty grid -> assumed m, n >= 1

# design:
# Dijkstra on the max step
# cost on edges |diff|: effort[r][c], relax, skip stale


import heapq


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(m * n log(m * n)), S: O(m * n)
def minimum_effort_path(heights):
    m = len(heights)
    n = len(heights[0])
    effort = []
    for _ in range(m):
        effort.append([float("inf")] * n)
    effort[0][0] = 0
    heap = [(0, 0, 0)]
    while heap:
        cur, r, c = heapq.heappop(heap)
        if r == m - 1 and c == n - 1:
            return cur
        if cur > effort[r][c]:
            continue
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            nxt = max(cur, abs(heights[nr][nc] - heights[r][c]))
            if nxt < effort[nr][nc]:
                effort[nr][nc] = nxt
                heapq.heappush(heap, (nxt, nr, nc))
    return -1


def test(label, heights, want):
    got = minimum_effort_path(heights)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("flat-detour", [[1, 1, 1], [9, 9, 1], [1, 1, 1]], 0)
    test("forced-climb", [[1, 5], [9, 4]], 4)
    test("single-cell", [[7]], 0)


main()


# follow-up:
# 1. threshold version -> BFS using only allowed elevation gaps
# 2. related problem -> advanced-graphs/must/swim-rising-water.py
