# LC 42 Trapping Rain Water (Hard) — two pointers with running side maxes
# height[i] = elevation of a width-1 bar; return how much rain water is trapped between
# the bars
#
# clarify:
# heights -> >= 0
# empty, or fewer than 3 bars -> 0
# the two ends -> hold no water
# overflow -> assume the total fits in int

import heapq

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# core idea: water at i = min(tallest left, tallest right) - height[i]; the lower side's
# max is that min, so settle the lower side and move it inward
# T: O(n), S: O(1)
def trap(height):
    left = 0
    right = len(height) - 1
    # tallest bar in height[0..left]
    left_max = 0
    # tallest bar in height[right..n-1]
    right_max = 0
    water = 0
    while left < right:
        # the shorter side is the limit: the other side has a wall at least as tall
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


# ==================== follow-up 1 ====================
# easiest to derive -> left_max[i], right_max[i] arrays; add min of the two - height[i]

# T: O(n), S: O(n)
def trap_arrays(height):
    n = len(height)
    # left_max[i] = tallest in height[0..i], right_max[i] = tallest in height[i..n-1]
    left_max = [0] * n
    right_max = [0] * n
    best = 0
    for i in range(n):
        best = max(best, height[i])
        left_max[i] = best
    best = 0
    for i in range(n - 1, -1, -1):
        best = max(best, height[i])
        right_max[i] = best
    water = 0
    for i in range(n):
        water += min(left_max[i], right_max[i]) - height[i]
    return water


# ==================== follow-up 2 ====================
# monotonic stack -> decreasing stack of positions; a taller bar pops and fills a layer

# layer = (min(height[left], height[i]) - height[bottom]) * (i - left - 1)
# T: O(n), S: O(n)
def trap_stack(height):
    # positions with non-increasing heights
    stack = []
    water = 0
    for i in range(len(height)):
        while stack and height[stack[-1]] < height[i]:
            bottom = stack.pop()
            if not stack:
                break
            left = stack[-1]
            depth = min(height[left], height[i]) - height[bottom]
            water += depth * (i - left - 1)
        stack.append(i)
    return water


# ==================== follow-up 3 ====================
# 2D (LC 407) -> min-heap of boundary cells, flood inward

# the lowest wall on the frontier fixes the water level of its neighbors
# T: O(mn log mn), S: O(mn)
def trap_2d(grid):
    rows = len(grid)
    cols = len(grid[0])
    visited = []
    for _ in range(rows):
        visited.append([False] * cols)
    # (wall level, r, c)
    heap = []
    for r in range(rows):
        for c in range(cols):
            if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                heapq.heappush(heap, (grid[r][c], r, c))
                visited[r][c] = True

    water = 0
    while heap:
        level, r, c = heapq.heappop(heap)
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < rows and 0 <= nc < cols) or visited[nr][nc]:
                continue
            visited[nr][nc] = True
            water += max(0, level - grid[nr][nc])
            heapq.heappush(heap, (max(level, grid[nr][nc]), nr, nc))
    return water


# ==================== tests ====================


def test(label, height, want):
    ok = trap(height) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-basin", [2, 0, 2], 2)
    test("uneven-walls", [3, 0, 1, 0, 2], 5)
    test("no-basin", [1, 2, 3], 0)
    test("empty", [], 0)


main()

# follow-up:
# 1. easiest to derive -> left_max[i], right_max[i] arrays; add min of the two - height[i]
# 2. monotonic stack -> decreasing stack of positions; a taller bar pops and fills a layer
# 3. 2D (LC 407) -> min-heap of boundary cells, flood inward
# 4. largest rectangle between two lines, not water -> 04-container-most-water
