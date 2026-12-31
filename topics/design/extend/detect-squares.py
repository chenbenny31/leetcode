# problem:
# LC 2013 Detect Squares
# Add points and count axis-aligned squares with a query corner

# clarify:
# duplicates -> count multiplicities

# design:
# cnt map; each point on query's x fixes the other corners


from collections import defaultdict


# add O(1), count O(points on that x)
# T: O(1) add, O(n) count, S: O(n)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    d = DetectSquares()
    d.add([1, 0])
    d.add([0, 1])
    d.add([1, 1])
    test("square", d.count([0, 0]), 1)
    d.add([1, 1])
    test("duplicates", d.count([0, 0]), 2)
    test("missing", d.count([0, 1]), 0)


main()


# follow-up:
# 1. rectangles -> allow any nonzero horizontal offset
# 2. related problem -> bit-math-matrix/must/max-points-on-a-line.py
