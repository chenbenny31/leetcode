# problem:
# LC 1102 Path With Maximum Minimum Value
# Maximize the minimum cell value on a path from top left to bottom right

# clarify:
# moves -> four directions

# design:
# mirror: max-heap on the path min


import heapq


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn*log(mn)), S: O(mn)
def maximum_minimum_path(grid):
    m = len(grid)
    n = len(grid[0])
    seen = {(0, 0)}
    # (-path min, row, col): the largest path min on top
    heap = [(-grid[0][0], 0, 0)]
    while heap:
        neg, r, c = heapq.heappop(heap)
        if r == m - 1 and c == n - 1:
            return -neg
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n or (nr, nc) in seen:
                continue
            seen.add((nr, nc))
            heapq.heappush(heap, (-min(-neg, grid[nr][nc]), nr, nc))
    return -1


def test(label, grid, want):
    ok = maximum_minimum_path(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("detour", [[5, 1], [4, 3]], 3)
    test("single", [[7]], 7)


main()


# follow-up:
# 1. threshold -> activate cells in descending order with DSU
# 2. related problem -> advanced-graphs/must/swim-rising-water.py
