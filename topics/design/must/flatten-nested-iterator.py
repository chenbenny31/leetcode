# problem:
# LC 341 Flatten Nested List Iterator (Medium)
# iterate a nested list of ints in order: next() = next int, hasNext() = one is left;
# lists may be empty or deeply nested

# clarify:
# empty sublists -> hasNext must skip them
# hasNext called several times in a row -> must be idempotent
# next without hasNext before it -> next calls hasNext itself
# input outlives the iterator -> keep references, no copy

# design:
# stack of (list, position)
# lazy DFS; hasNext descends into lists and pops finished ones until an int is on top


# minimal stand-in for LC's NestedInteger interface
class NestedInteger:
    def __init__(self, is_int, val, items):
        self.is_int = is_int
        self.val = val
        self.items = items

    def isInteger(self):
        return self.is_int

    def getInteger(self):
        return self.val

    def getList(self):
        return self.items


# T: O(1) amortized per call (each list is pushed and popped once), S: O(depth)
class NestedIterator:
    def __init__(self, nestedList):
        # [list, next position in it]; the top = the innermost list being walked
        self.stack = [[nestedList, 0]]

    def next(self):
        # makes sure an int is on top
        self.hasNext()
        top = self.stack[-1]
        val = top[0][top[1]].getInteger()
        top[1] += 1
        return val

    def hasNext(self):
        while self.stack:
            top = self.stack[-1]
            items = top[0]
            pos = top[1]
            if pos == len(items):
                self.stack.pop()
                continue
            cur = items[pos]
            if cur.isInteger():
                return True
            # step past the sublist first so the parent resumes after it
            top[1] += 1
            self.stack.append([cur.getList(), 0])
        return False


def test(label, nested, want):
    it = NestedIterator(nested)
    got = []
    while it.hasNext():
        got.append(it.next())
    print(label, "PASS" if got == want else "FAIL")


def main():
    one, two, three, four, five, six = [NestedInteger(True, i, []) for i in range(1, 7)]
    pair = NestedInteger(False, 0, [two, three])
    test("mixed", [one, pair, four], [1, 2, 3, 4])
    deep = five
    for _ in range(3):
        deep = NestedInteger(False, 0, [deep])
    test("deep", [deep, six], [5, 6])
    empty = NestedInteger(False, 0, [])
    test("empty-lists", [empty, NestedInteger(False, 0, [empty])], [])


main()


# ==================== follow-up 1 ====================
# simplest version -> dfs-flatten into a list in the constructor; O(total) memory

class EagerIterator:
    def __init__(self, nestedList):
        self.vals = []
        self.pos = 0

        def dfs(items):
            for item in items:
                if item.isInteger():
                    self.vals.append(item.getInteger())
                else:
                    dfs(item.getList())

        dfs(nestedList)

    def next(self):
        val = self.vals[self.pos]
        self.pos += 1
        return val

    def hasNext(self):
        return self.pos < len(self.vals)


# ==================== follow-up 2 ====================
# standalone: design/extend/flatten-2d-vector.py
# 2D list only (LC 251) -> (row, col) positions; hasNext skips finished and empty rows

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
