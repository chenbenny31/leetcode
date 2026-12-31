# problem:
# LC 641 Design Circular Deque
# Support bounded insertions and deletions at both ends

# clarify:
# overflow -> reject the operation

# design:
# insert_front: head = (head - 1) % k


class MyCircularQueue:
    def __init__(self, k):
        # circular storage; capacity = len(data)
        self.data = [0] * k
        # slot of the front element
        self.head = 0
        # num of stored elements
        self.cnt = 0

    def enQueue(self, val):
        if self.isFull():
            return False
        # first free slot after the last element
        tail = (self.head + self.cnt) % len(self.data)
        self.data[tail] = val
        self.cnt += 1
        return True

    def deQueue(self):
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % len(self.data)
        self.cnt -= 1
        return True

    def Front(self):
        if self.isEmpty():
            return -1
        return self.data[self.head]

    def Rear(self):
        if self.isEmpty():
            return -1
        last = (self.head + self.cnt - 1) % len(self.data)
        return self.data[last]

    def isEmpty(self):
        return self.cnt == 0

    def isFull(self):
        return self.cnt == len(self.data)


# C++: (head - 1 + k) % k
# T: O(1), S: O(k)
class MyCircularDeque(MyCircularQueue):
    def insertFront(self, val):
        if self.isFull():
            return False
        self.head = (self.head - 1) % len(self.data)
        self.data[self.head] = val
        self.cnt += 1
        return True

    def insertLast(self, val):
        return self.enQueue(val)

    def deleteFront(self):
        return self.deQueue()

    def deleteLast(self):
        if self.isEmpty():
            return False
        self.cnt -= 1
        return True


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    q = MyCircularDeque(1)
    test("full", q.insertFront(2) and (not q.insertLast(3)), True)
    test("drained", q.deleteLast() and q.isEmpty(), True)
    test("empty-last", q.deleteLast(), False)
    test("empty-front", q.deleteFront(), False)
    test("refill", q.insertLast(4), True)
    test("full-front", q.insertFront(1), False)
    test("front", q.Front(), 4)
    test("rear", q.Rear(), 4)
    test("remove", q.deleteFront(), True)
    test("no-front", q.Front(), -1)
    test("no-rear", q.Rear(), -1)


main()


# follow-up:
# 1. resizable -> copy live entries in logical order
# 2. related problem -> design/must/circular-queue.py
