# LC 622 Design Circular Queue (Medium) — ring buffer, head + cnt
# fixed capacity k; enQueue / deQueue return False when full / empty
# Front / Rear return -1 when empty; isEmpty, isFull
#
# clarify:
# k >= 1 -> % len(data) is safe
# values >= 0 -> -1 is a safe "empty" answer
# single-threaded -> no lock; blocking queue -> follow-up

import threading


# core idea: array + head slot + cnt; tail slot = (head + cnt) % k; cnt tells full from
# empty
# T: O(1) per op, S: O(k)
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


# ==================== follow-up 1 ====================
# no cnt field -> one unused slot: empty iff head == tail, full iff next(tail) == head

class SpareSlotQueue:
    def __init__(self, k):
        # one slot stays unused, so full and empty look different
        self.data = [0] * (k + 1)
        self.head = 0
        # the next free slot
        self.tail = 0

    def enQueue(self, val):
        if self.isFull():
            return False
        self.data[self.tail] = val
        self.tail = (self.tail + 1) % len(self.data)
        return True

    def deQueue(self):
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % len(self.data)
        return True

    def Front(self):
        if self.isEmpty():
            return -1
        return self.data[self.head]

    def Rear(self):
        if self.isEmpty():
            return -1
        # C++: add len before %, (tail - 1) % len is negative at tail 0
        return self.data[(self.tail - 1) % len(self.data)]

    def isEmpty(self):
        return self.head == self.tail

    def isFull(self):
        return (self.tail + 1) % len(self.data) == self.head


# ==================== follow-up 2 ====================
# thread-safe blocking queue -> lock + conditions not_full / not_empty; wait in a loop

class BlockingQueue:
    def __init__(self, k):
        self.q = MyCircularQueue(k)
        # one lock shared by both conditions
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    def put(self, val):
        with self.lock:
            # a loop: a woken thread must check again
            while self.q.isFull():
                self.not_full.wait()
            self.q.enQueue(val)
            self.not_empty.notify()

    def get(self):
        with self.lock:
            while self.q.isEmpty():
                self.not_empty.wait()
            val = self.q.Front()
            self.q.deQueue()
            self.not_full.notify()
            return val


# ==================== follow-up 3 ====================
# deque at both ends (LC 641) -> insert_front: head = (head - 1) % k

# C++: (head - 1 + k) % k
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


# ==================== tests ====================


def main():
    q = MyCircularQueue(2)
    q.enQueue(1)
    q.enQueue(2)
    print("reject-full-False", q.enQueue(3))
    q.deQueue()
    q.enQueue(3)
    print("wrap-front-2", q.Front())
    print("wrap-rear-3", q.Rear())
    q.deQueue()
    q.deQueue()
    print("empty-front-minus-1", q.Front())


main()

# follow-up:
# 1. no cnt field -> one unused slot: empty iff head == tail, full iff next(tail) == head
# 2. thread-safe blocking queue -> lock + conditions not_full / not_empty; wait in a loop
# 3. deque at both ends (LC 641) -> insert_front: head = (head - 1) % k
