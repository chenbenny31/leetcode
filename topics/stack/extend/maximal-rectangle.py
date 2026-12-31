# problem:
# LC 85 Maximal Rectangle (Hard)
# matrix of '0' / '1' chars; return the area of the largest rectangle of only '1'

# clarify:
# cell type -> chars, not ints
# empty matrix -> 0
# all zeros -> 0
# area fits in int -> yes

# design:
# histogram per row + monotonic stack
# heights per row, run this on each row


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


# cells are '0' / '1' chars
# T: O(m * n), S: O(n)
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


def test(label, matrix, want):
    got = maximal_rectangle(matrix)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [['1', '0', '1', '1'], ['1', '1', '1', '1'], ['0', '1', '1', '1']], 6)
    test("broken-col", [['1'], ['0'], ['1']], 1)
    test("all-zeros", [['0', '0']], 0)
    test("empty", [], 0)


main()


# follow-up:
# 1. square only -> DP with top, left and diagonal neighbors
# 2. related problem -> stack/must/largest-rectangle-histogram.py
