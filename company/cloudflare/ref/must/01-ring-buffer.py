# 01 · Thread-Safe Circular Queue (Cloudflare, reported, Medium) — ring buffer + lock
# fixed cap; put(val) adds at the tail and returns False when full; get() removes
# the oldest and returns None when empty; size(); safe to call from several threads
# (PracHub's list: "a thread-safe circular queue with unit tests"; no first-hand post.
# First-hand posts say only "implement a ring buffer": that is must/15)
#
# clarify:
# full -> reject the new value
# empty get -> None, no blocking
# cap >= 1 -> % cap is safe
# None as a value -> not allowed, it means "empty"

import threading


# core idea: fixed list + head + count; the tail is (head + count) % cap; one lock
# T: O(1) per op, S: O(cap)
class RingQueue:
    def __init__(self, cap):
        # data[(head + i) % cap] = i-th oldest element
        self.data = [None] * cap
        # slot of the oldest element
        self.head = 0
        # num of stored elements
        self.count = 0
        # guards data, head and count
        self.lock = threading.Lock()

    def put(self, val):
        with self.lock:
            if self.count == len(self.data):
                return False
            tail = (self.head + self.count) % len(self.data)
            self.data[tail] = val
            self.count += 1
            return True

    def get(self):
        with self.lock:
            if self.count == 0:
                return None
            val = self.data[self.head]
            self.head = (self.head + 1) % len(self.data)
            self.count -= 1
            return val

    def size(self):
        with self.lock:
            return self.count


# ==================== follow-up 1 ====================
# blocking put / get (producer / consumer) -> threading.Condition; wait in a while loop

# put waits while full, get waits while empty; both conditions share the one lock
class BlockingRing:
    def __init__(self, cap):
        self.data = [None] * cap
        self.head = 0
        self.count = 0
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    def put(self, val):
        with self.lock:
            # a loop, not an if: another thread may take the slot before this one wakes
            while self.count == len(self.data):
                self.not_full.wait()
            tail = (self.head + self.count) % len(self.data)
            self.data[tail] = val
            self.count += 1
            self.not_empty.notify()

    def get(self):
        with self.lock:
            while self.count == 0:
                self.not_empty.wait()
            val = self.data[self.head]
            self.head = (self.head + 1) % len(self.data)
            self.count -= 1
            self.not_full.notify()
            return val


# ==================== tests ====================


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    q = RingQueue(2)
    check("empty-get", q.get() is None)
    check("put", q.put(1) and q.put(2))
    check("full-rejects", not q.put(3) and q.size() == 2)
    check("fifo", q.get() == 1)
    q.put(3)
    check("wraparound", q.get() == 2 and q.get() == 3)
    check("empty-again", q.get() is None and q.size() == 0)

    one = RingQueue(1)
    one.put(7)
    one.get()
    check("capacity-one-reuse", one.put(8) and one.get() == 8)

    shared = RingQueue(1000)
    threads = []
    for _ in range(4):
        worker = threading.Thread(target=lambda: [shared.put(1) for _ in range(250)])
        threads.append(worker)
        worker.start()
    for worker in threads:
        worker.join()
    check("four-writers", shared.size() == 1000)


main()
