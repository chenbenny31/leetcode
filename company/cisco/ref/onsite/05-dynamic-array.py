# Growing list / dynamic array (Cisco question bank, PracHub 2026-11), Python version
# the way the prompt is written: a fixed buffer [None] * cap, no list.insert / pop.
# add(v); insert(i, v) with 0 <= i <= size; get(i) / set(i, v) / remove(i) with
# 0 <= i < size, else IndexError; size(); capacity(). A full buffer doubles.
# core idea: copy into a buffer twice as big when full; shift by hand for insert / remove.


# T: add amortized O(1); insert / remove O(n); get / set O(1). S: O(capacity).
class GrowingList:
    def __init__(self, initial_capacity):
        # buf[0..count) = the elements; the rest is unused
        self.buf = [None] * initial_capacity
        self.count = 0

    def grow(self):
        bigger = [None] * (len(self.buf) * 2)
        for idx in range(self.count):
            bigger[idx] = self.buf[idx]
        self.buf = bigger

    def insert(self, index, value):
        # check the index before growing
        if index < 0 or index > self.count:
            raise IndexError(index)
        if self.count == len(self.buf):
            self.grow()
        # shift right from the end so nothing is overwritten before it is copied
        for idx in range(self.count, index, -1):
            self.buf[idx] = self.buf[idx - 1]
        self.buf[index] = value
        self.count += 1

    def add(self, value):
        self.insert(self.count, value)

    def check_index(self, index):
        if index < 0 or index >= self.count:
            raise IndexError(index)

    def get(self, index):
        self.check_index(index)
        return self.buf[index]

    def set(self, index, value):
        self.check_index(index)
        self.buf[index] = value

    def remove(self, index):
        self.check_index(index)
        value = self.buf[index]
        # shift left from the removed slot forward
        for idx in range(index, self.count - 1):
            self.buf[idx] = self.buf[idx + 1]
        self.count -= 1
        self.buf[self.count] = None
        return value

    def size(self):
        return self.count

    def capacity(self):
        return len(self.buf)


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    gl = GrowingList(2)
    gl.add(1)
    gl.add(2)
    gl.add(3)
    check("doubles", gl.capacity() == 4 and gl.size() == 3)
    gl.insert(0, 0)
    check("insert-front", gl.get(0) == 0 and gl.get(3) == 3)
    check("remove-shifts", gl.remove(1) == 1 and gl.get(1) == 2 and gl.size() == 3)
    try:
        gl.get(3)
        check("bad-index", False)
    except IndexError:
        check("bad-index", True)


main()

# follow-up:
# 1. shrink -> halve at size == capacity / 4 so add / remove at the edge doesn't thrash
# 2. O(1) at the front -> circular buffer with a head index (a deque)
