# problem:
# LC 251 Flatten 2D Vector
# Iterate through rows of integers in row-major order

# clarify:
# empty rows -> skip

# design:
# (row, col) positions; hasNext skips finished and empty rows


# T: O(rows+items), S: O(1)
class Vector2D:
    def __init__(self, rows):
        self.rows = rows
        self.row = 0
        self.col = 0

    def hasNext(self):
        while self.row < len(self.rows) and self.col == len(self.rows[self.row]):
            self.row += 1
            self.col = 0
        return self.row < len(self.rows)

    def next(self):
        self.hasNext()
        val = self.rows[self.row][self.col]
        self.col += 1
        return val


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    v = Vector2D([[], [3], []])
    test("skip-empty", v.hasNext() and v.next() == 3, True)
    test("exhausted", v.hasNext(), False)


main()


# follow-up:
# 1. nested lists -> stack of iterator positions
# 2. related problem -> design/must/flatten-nested-iterator.py
