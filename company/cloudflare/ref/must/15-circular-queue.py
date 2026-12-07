# 15 · Design Circular Queue (Cloudflare phone screens 2024, 2025-03, 2025-12) — LC 622
# fixed capacity k; en_queue / de_queue return False when full / empty;
# front / rear return -1 when empty; is_empty, is_full. The reports say "LC 622 with a
# change" without naming it; the follow-ups list the likely ones. Thread-safe: must/01
#
# clarify:
# k >= 1 -> % k is safe
# values >= 0 -> -1 is a safe "empty" answer
# full -> reject the new value; overwrite the oldest is a follow-up

import threading


# core idea: fixed list + head idx + count; the tail slot is (head + count) % k;
# count tells full from empty
# T: O(1) per op, S: O(k)
class MyCircularQueue:
    def __init__(self, k):
        # circular storage, len k
        self.data = [0] * k
        # idx of the front element
        self.head = 0
        # num of stored elements
        self.count = 0

    def en_queue(self, value):
        if self.is_full():
            return False
        # first free slot after the last element
        tail = (self.head + self.count) % len(self.data)
        self.data[tail] = value
        self.count += 1
        return True

    def de_queue(self):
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


# ==================== follow-up 1 ====================
# overwrite the oldest when full (last k samples) -> write at tail, move head forward

# never rejects: a full queue drops its front to make room
class OverwriteQueue(MyCircularQueue):
    def en_queue(self, value):
        if self.is_full():
            self.head = (self.head + 1) % len(self.data)
            self.count -= 1
        return super().en_queue(value)


# ==================== follow-up 2 ====================
# average of the last k values (RTT window) -> running sum; subtract on overwrite

class RttWindow:
    def __init__(self, k):
        # data[i % k] = the i-th sample, while it is one of the last k
        self.data = [0] * k
        # num of samples ever added
        self.seen = 0
        # sum of the samples in data
        self.total = 0

    def add(self, rtt):
        idx = self.seen % len(self.data)
        # the slot holds the sample leaving the window (0 before the window is full)
        self.total -= self.data[idx]
        self.data[idx] = rtt
        self.total += rtt
        self.seen += 1

    def average(self):
        if self.seen == 0:
            return 0
        return self.total / min(self.seen, len(self.data))


# ==================== follow-up 3 ====================
# thread-safe -> one lock around every method (must/01)

# every method that reads or writes head / count takes the lock. is_empty / is_full
# stay unlocked: they read one int and are called from inside the locked methods
# (a Lock can't be taken twice by one thread; an RLock could)
class LockedQueue(MyCircularQueue):
    def __init__(self, k):
        super().__init__(k)
        self.lock = threading.Lock()

    def en_queue(self, value):
        with self.lock:
            return super().en_queue(value)

    def de_queue(self):
        with self.lock:
            return super().de_queue()

    def front(self):
        with self.lock:
            return super().front()

    def rear(self):
        with self.lock:
            return super().rear()


# ==================== follow-up 4 ====================
# blocking put / get -> one lock + conditions not_full / not_empty

class BlockingQueue(MyCircularQueue):
    def __init__(self, k):
        super().__init__(k)
        self.lock = threading.Lock()
        # both conditions share the lock
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    def put(self, value):
        with self.not_full:
            # a loop: another thread may fill the slot before this one wakes up
            while self.is_full():
                self.not_full.wait()
            self.en_queue(value)
            self.not_empty.notify()

    def take(self):
        with self.not_empty:
            while self.is_empty():
                self.not_empty.wait()
            value = self.front()
            self.de_queue()
            self.not_full.notify()
            return value


# ==================== follow-up 5 ====================
# no count field -> one slot unused: empty = head == tail, full = next(tail) == head

class SlotQueue:
    def __init__(self, k):
        # k + 1 slots: one always stays empty, so head == tail only when empty
        self.data = [0] * (k + 1)
        # idx of the front value / idx where the next value goes
        self.head = 0
        self.tail = 0

    def en_queue(self, value):
        if self.is_full():
            return False
        self.data[self.tail] = value
        self.tail = (self.tail + 1) % len(self.data)
        return True

    def de_queue(self):
        if self.is_empty():
            return False
        self.head = (self.head + 1) % len(self.data)
        return True

    def front(self):
        if self.is_empty():
            return -1
        return self.data[self.head]

    def rear(self):
        if self.is_empty():
            return -1
        # Python's % keeps -1 % n non-negative
        return self.data[(self.tail - 1) % len(self.data)]

    def is_empty(self):
        return self.head == self.tail

    def is_full(self):
        return (self.tail + 1) % len(self.data) == self.head


# ==================== follow-up 6 ====================
# grow when full -> new list of 2k, copy in order from head, head = 0

# never full: double the storage and copy the values in order; amortized O(1)
class GrowingQueue(MyCircularQueue):
    def en_queue(self, value):
        if self.is_full():
            old = self.data
            self.data = [0] * (2 * len(old))
            for i in range(self.count):
                self.data[i] = old[(self.head + i) % len(old)]
            self.head = 0
        return super().en_queue(value)


# ==================== follow-up 7 ====================
# deque (LC 641) -> insert_front: head = (head - 1) % k, then write at head

# get_front / get_rear are front / rear
class MyCircularDeque(MyCircularQueue):
    def insert_front(self, value):
        if self.is_full():
            return False
        self.head = (self.head - 1) % len(self.data)
        self.data[self.head] = value
        self.count += 1
        return True

    def insert_last(self, value):
        return self.en_queue(value)

    def delete_front(self):
        return self.de_queue()

    def delete_last(self):
        if self.is_empty():
            return False
        self.count -= 1
        return True


# ==================== tests ====================


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    q = MyCircularQueue(2)
    test("empty-front", q.front(), -1)
    test("empty-rear", q.rear(), -1)
    test("empty-dequeue", q.de_queue(), False)
    test("enqueue", q.en_queue(1), True)
    q.en_queue(2)
    test("full", q.is_full(), True)
    test("reject-when-full", q.en_queue(3), False)
    q.de_queue()
    q.en_queue(3)
    test("wrap-front", q.front(), 2)
    test("wrap-rear", q.rear(), 3)
    q.de_queue()
    q.de_queue()
    test("empty-again", q.is_empty(), True)


main()

# follow-up:
# 1. overwrite the oldest when full (last k samples) -> write at tail, move head forward
# 2. average of the last k values (RTT window) -> running sum; subtract on overwrite
# 3. thread-safe -> one lock around every method (must/01)
# 4. blocking put / get -> one lock + conditions not_full / not_empty
# 5. no count field -> one slot unused: empty = head == tail, full = next(tail) == head
# 6. grow when full -> new list of 2k, copy in order from head, head = 0
# 7. deque (LC 641) -> insert_front: head = (head - 1) % k, then write at head
