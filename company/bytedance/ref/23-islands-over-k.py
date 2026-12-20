# 23 · Inner Islands Larger Than K (TikTok 27NG VO, xhs [13], possibly an ad account)
# grid of 0 / 1, 1 is land, 4-directional. Count islands whose area is strictly
# greater than k and that have no cell on the grid border. (LC 200 + 695 + 1254.)
#
# clarify:
# empty grid -> 0
# touching the border -> the whole island is excluded, but still visit all of it,
# or its other cells get counted later as a new island
# area == k -> not counted (strictly greater)
# core idea: iterative DFS per island collecting area and a touches-border flag.

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


# T: O(R * C), S: O(R * C) for seen and the stack
def count_inner_islands(grid, k):
    rows = len(grid)
    if rows == 0:
        return 0
    cols = len(grid[0])
    # seen[r][c] = cell already pushed by some island's DFS
    seen = [[False] * cols for _ in range(rows)]
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or seen[r][c]:
                continue
            seen[r][c] = True
            stack = [(r, c)]
            area = 0
            touches = False
            while stack:
                cur_r, cur_c = stack.pop()
                area += 1
                if cur_r == 0 or cur_r == rows - 1 or cur_c == 0 or cur_c == cols - 1:
                    touches = True
                for dr, dc in DIRS:
                    nr = cur_r + dr
                    nc = cur_c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 \
                            and not seen[nr][nc]:
                        seen[nr][nc] = True
                        stack.append((nr, nc))
            if area > k and not touches:
                count += 1
    return count


def test(label, grid, k, want):
    print(label, "PASS" if count_inner_islands(grid, k) == want else "FAIL")


def main():
    center = [[0, 0, 0],
              [0, 1, 0],
              [0, 0, 0]]
    test("empty", [], 0, 0)
    test("inner-island", center, 0, 1)
    test("area-equals-k", center, 1, 0)
    # one island: starts on the border, then runs inward
    hook = [[1, 0, 0, 0],
            [1, 1, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 0]]
    test("border-island-fully-visited", hook, 0, 0)


main()

# follow-up:
# 1. grid too big for memory -> stream row strips, union-find labels across strip edges
# 2. deep islands -> already a stack; recursive DFS would hit Python's recursion limit
# 3. output each island's cells -> collect (cur_r, cur_c) into a list per island
# 4. shortest path in a maze (0 open, 1 wall) -> same grid walk as BFS, count levels
