# problem:
# LC 939 Minimum Area Rectangle
# Return the smallest area of an axis-aligned rectangle formed by given points

# clarify:
# none -> zero

# design:
# set; diagonal pairs, check 2 corners


# 0 if none
# T: O(n^2), S: O(n)
def min_area_rect(points):
    seen = set()
    best = 0
    for x1, y1 in points:
        for x2, y2 in seen:
            if x1 == x2 or y1 == y2:
                continue
            if (x1, y2) in seen and (x2, y1) in seen:
                area = abs(x1 - x2) * abs(y1 - y2)
                if best == 0 or area < best:
                    best = area
        seen.add((x1, y1))
    return best


def test(label, points, want):
    ok = min_area_rect(points) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("rectangle", [[0, 0], [0, 2], [1, 0], [1, 2]], 2)
    test("single", [[0, 0]], 0)


main()


# follow-up:
# 1. allow rotation -> group diagonals by midpoint and length
# 2. related problem -> bit-math-matrix/must/max-points-on-a-line.py
