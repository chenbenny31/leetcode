# problem:
# LC 885 Spiral Matrix III
# List grid coordinates in an outward clockwise spiral starting at the given cell

# clarify:
# off-grid steps -> skip in output

# design:
# arm lens 1,1,2,2,...; keep in-bounds cells


TURNS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


# T: O(max(m,n)^2), S: O(mn)
def spiral_from(m, n, start_row, start_col):
    result = [[start_row, start_col]]
    r = start_row
    c = start_col
    d = 0
    length = 1
    while len(result) < m * n:
        # two arms share one len
        for _ in range(2):
            for _ in range(length):
                r += TURNS[d][0]
                c += TURNS[d][1]
                if 0 <= r < m and 0 <= c < n:
                    result.append([r, c])
            d = (d + 1) % 4
        length += 1
    return result


def test(label, m, n, start_row, start_col, want):
    ok = len(spiral_from(m, n, start_row, start_col)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("rectangle", 2, 3, 0, 1, 6)
    test("single", 1, 1, 0, 0, 1)


main()


# follow-up:
# 1. counterclockwise -> reverse turn order
# 2. related problem -> bit-math-matrix/must/spiral-matrix.py
