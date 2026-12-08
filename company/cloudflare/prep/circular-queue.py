"""
clarify:
    k >= 1: %k is safe
    valuse >= 0, -1 for empty
    full -> rej new val
"""

# fixed-list + head + count, tail is (head + count) % k
# T: O(1) per op, S: O(k)
class MyCircularQueue:
    def __init__(self, k):
        self.data = [0] * k
        self.head = 0
        self.count = 0
        
    def enqueue(self, value):
        if self.is_full():
            return False
        tail = (self.head + self.count) % len(self.data)
        self.data[tail] = value
        self.count += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return False
        self.head = (self.head + 1) % len(self.data)
        self.count -= 1
        return True

    def front(self):
        if self.is_empty():
            return -1
        return self.data[self.head]

    def rear(self):
        if self.is_empty():
            return -1
        last = (self.head + self.count - 1) % len(self.data)
        return self.data[last]

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == len(self.data)

def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    q = MyCircularQueue(2)
    test("empty-front", q.front(), -1)
    test("empty-rear", q.rear(), -1)
    test("empty-dequeue", q.dequeue(), False)
    test("enqueue", q.enqueue(1), True)
    q.enqueue(2)
    test("full", q.is_full(), True)
    test("reject-when-full", q.enqueue(3), False)
    q.dequeue()
    q.enqueue(3)
    test("wrap-front", q.front(), 2)
    test("wrap-rear", q.rear(), 3)
    q.dequeue()
    q.dequeue()
    test("empty-again", q.is_empty(), True)


main()
