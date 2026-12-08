"""
clarify:
    full put -> rej new val
    empty get -> None
    cap >= 1, %cap is safe
    None as a val -> not allowed, means "empty"
"""

import threading

# fixed-list + head + count, tail is (head + count) % cap, one lock
# T: O(1) per op, S: O(cap)
class RingQueue:
    def __init__(self, cap):
        self.data = [None] * cap
        self.head = 0
        self.count = 0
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


