# problem:
# LC 84 Largest Rectangle in Histogram (Hard)
# bars of width 1 with the given heights; return the area of the largest rectangle

# clarify:
# heights -> >= 0
# empty -> 0
# may heights be modified? -> no, work on a copy
# overflow -> assume the area fits in int

# design:
# monotonic increasing stack
# when a bar is popped, the cur bar and the new top are its first lower bars on the
# right and left, so its widest rectangle is known


# T: O(n), S: O(n)
def largest_rectangle_area(heights):
    # sentinel 0 flushes every bar left on the stack
    heights = heights + [0]
    # positions with strictly increasing heights
    stack = []
    best = 0
    for i in range(len(heights)):
        while stack and heights[stack[-1]] >= heights[i]:
            height = heights[stack.pop()]
            # first lower bar on the left, -1 if none
            left = -1
            if stack:
                left = stack[-1]
            width = i - left - 1
            best = max(best, height * width)
        stack.append(i)
    return best


def test(label, heights, want):
    ok = largest_rectangle_area(heights) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("plateau", [1, 3, 3, 1], 6)
    test("increasing", [1, 2, 3], 4)
    test("low-and-wide", [2, 1, 2, 1, 2], 5)
    test("single", [5], 5)


main()


# ==================== follow-up 1 ====================
# standalone: stack/extend/maximal-rectangle.py
# maximal rectangle in 0/1 matrix (LC 85) -> heights per row, run this on each row

# cells are '0' / '1' chars. T: O(m * n), S: O(n)
def maximal_rectangle(matrix):
    if not matrix:
        return 0
    m = len(matrix)
    n = len(matrix[0])
    # heights[c] = run of '1' in column c ending at the cur row
    heights = [0] * n
    best = 0
    for r in range(m):
        for c in range(n):
            if matrix[r][c] == "1":
                heights[c] += 1
            else:
                heights[c] = 0
        best = max(best, largest_rectangle_area(heights))
    return best


# ==================== follow-up 2 ====================
# easier to explain -> first lower bar on each side by two stack passes, then per bar

# T: O(n), S: O(n)
def largest_rectangle_two_pass(heights):
    n = len(heights)
    # left[i] / right[i] = first lower bar on that side, -1 / n if none
    left = [-1] * n
    right = [n] * n
    stack = []
    for i in range(n):
        while stack and heights[stack[-1]] >= heights[i]:
            stack.pop()
        if stack:
            left[i] = stack[-1]
        stack.append(i)
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and heights[stack[-1]] >= heights[i]:
            stack.pop()
        if stack:
            right[i] = stack[-1]
        stack.append(i)

    best = 0
    for i in range(n):
        best = max(best, heights[i] * (right[i] - left[i] - 1))
    return best
