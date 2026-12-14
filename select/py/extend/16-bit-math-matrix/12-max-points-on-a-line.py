# LC 149 Max Points on a Line (Hard) — geometry with hashing (normalized slope)
# points[i] = [x, y]; return the max num of points on one straight line
#
# clarify:
# dup points -> LC: all distinct; else follow-up
# coordinate range -> C++: dy, dx must fit in int
# vertical / horizontal lines -> covered by the reduced (dy, dx), no division
# n size -> small enough for O(n^2)

import random
from collections import defaultdict


# Euclid; gcd(a, 0) = a
def gcd(a, b):
    while b != 0:
        rest = a % b
        a = b
        b = rest
    return a


# the direction (dy, dx) != (0, 0) in lowest terms, one sign per line
def slope_key(dy, dx):
    common = gcd(abs(dy), abs(dx))
    # exact divisions, so // matches C++ / on negatives too
    dy //= common
    dx //= common
    # dx > 0, or vertical with dy > 0
    if dx < 0 or (dx == 0 and dy < 0):
        dy = -dy
        dx = -dx
    return (dy, dx)


# core idea: fix an anchor; points on one line through it share a slope; cnt the slopes
# as reduced (dy, dx) pairs
# T: O(n^2 log C) for the gcds, C = coordinate range, S: O(n)
def max_points(points):
    n = len(points)
    best = min(n, 1)
    for anchor in range(n):
        # counts[slope from anchor] = points seen in that direction
        counts = defaultdict(int)
        # other > anchor is enough: the first point of the best line sees the rest
        for other in range(anchor + 1, n):
            dy = points[other][1] - points[anchor][1]
            dx = points[other][0] - points[anchor][0]
            key = slope_key(dy, dx)
            counts[key] += 1
            best = max(best, counts[key] + 1)
    return best


# ==================== follow-up 1 ====================
# all points collinear? (Google) -> first two distinct a, b; all (b-a) x (p-a) == 0

# C++: long long for the cross product
def cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


# T: O(n), S: O(1)
def all_collinear(points):
    if not points:
        return True
    a = points[0]
    b = None
    for p in points:
        if b is None:
            if p != a:
                b = p
        elif cross(a, b, p) != 0:
            return False
    return True


# ==================== follow-up 2 ====================
# dup points -> cnt the copies of the anchor, add them to every slope's cnt

def max_points_dups(points):
    n = len(points)
    best = 0
    for anchor in range(n):
        counts = defaultdict(int)
        # copies of the anchor, itself included
        same = 1
        longest = 0
        for other in range(anchor + 1, n):
            dy = points[other][1] - points[anchor][1]
            dx = points[other][0] - points[anchor][0]
            if dy == 0 and dx == 0:
                same += 1
                continue
            key = slope_key(dy, dx)
            counts[key] += 1
            longest = max(longest, counts[key])
        best = max(best, same + longest)
    return best


# ==================== follow-up 4 ====================
# detect squares (LC 2013) -> cnt map; each point on query's x fixes the other corners

# add O(1), count O(points on that x)
class DetectSquares:
    def __init__(self):
        # counts[(x, y)] = copies added
        self.counts = defaultdict(int)
        # columns[x] = distinct y values on that x
        self.columns = defaultdict(list)

    def add(self, point):
        x, y = point
        if self.counts[(x, y)] == 0:
            self.columns[x].append(y)
        self.counts[(x, y)] += 1

    def count(self, point):
        x, y = point
        total = 0
        for other_y in self.columns.get(x, []):
            side = other_y - y
            if side == 0:
                continue
            # the square lies left or right of the vertical side
            for other_x in [x - side, x + side]:
                ways = self.counts.get((other_x, y), 0)
                ways *= self.counts.get((other_x, other_y), 0)
                total += self.counts[(x, other_y)] * ways
        return total


# ==================== follow-up 5 ====================
# max-area rectangle, any angle (Google) -> pairs grouped by (midpoint, len)

def squared_dist(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


# distinct points; 0 if no rectangle. T: O(n^2) pairs + pairs within a group
def max_rectangle_area(points):
    n = len(points)
    # two diagonals of a rectangle share the midpoint * 2 and the squared len
    groups = defaultdict(list)
    best = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            sum_x = points[i][0] + points[j][0]
            sum_y = points[i][1] + points[j][1]
            key = (sum_x, sum_y, squared_dist(points[i], points[j]))
            p = points[i]
            for q1, q2 in groups[key]:
                # diagonals (p, _) and (q1, q2): the sides are p-q1 and p-q2
                area = (squared_dist(p, q1) * squared_dist(p, q2)) ** 0.5
                best = max(best, area)
            groups[key].append((points[i], points[j]))
    return best


# ==================== follow-up 6 ====================
# min area rectangle, axis-aligned (LC 939) -> set; diagonal pairs, check 2 corners

# 0 if none. T: O(n^2), S: O(n)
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


# ==================== follow-up 7 ====================
# a line holds over half the points -> try random pairs, verify each in O(n)

# distinct points; 0 = none found. A try hits with prob about 1 / 4: expected O(n)
def majority_line(points, tries=60):
    n = len(points)
    if n < 2:
        return 0
    for _ in range(tries):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        if i == j:
            continue
        on_line = 0
        for p in points:
            if cross(points[i], points[j], p) == 0:
                on_line += 1
        if on_line * 2 > n:
            return on_line
    return 0


# ==================== tests ====================


def test(label, points, want):
    ok = max_points(points) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("axis-lines", [[0, 0], [0, 1], [0, 2], [0, 3], [1, 0], [2, 0]], 4)
    test("opposite-sides", [[1, 1], [0, 0], [2, 2], [3, 1]], 3)
    test("reduced-slope", [[0, 0], [2, 4], [3, 6], [1, 3]], 3)
    test("single-point", [[5, 5]], 1)


main()

# follow-up:
# 1. all points collinear? (Google) -> first two distinct a, b; all (b-a) x (p-a) == 0
# 2. dup points -> cnt the copies of the anchor, add them to every slope's cnt
# 3. why not float slopes -> dy / dx rounds; the reduced int pair is exact, has vertical
# 4. detect squares (LC 2013) -> cnt map; each point on query's x fixes the other corners
# 5. max-area rectangle, any angle (Google) -> pairs grouped by (midpoint, len)
# 6. min area rectangle, axis-aligned (LC 939) -> set; diagonal pairs, check 2 corners
# 7. a line holds over half the points -> try random pairs, verify each in O(n)
