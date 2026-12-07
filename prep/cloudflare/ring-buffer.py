"""
ring buf + lock fixed cap: put(x) adds at tail and return False when full
get() removes the oldest and return None when empty, safe for multi-threads call

claify:
    full -> rej the new val OR overwrite the oldest
    empty get -> None, no blocking or blocking
    cap >= 1 -> %cap is safe
    None not allowed as value
"""

import threading

# fixed list + head + count; tail is (head + count) % cap, one lock
# T: O(1) per op, S: O(cap)
class RingQueue:
    def __init__(self, cap):
        self.data = [None] * cap  # data[(head + i) % cap] = i-th oldest elem
        self.head = 0  # idx of oldest elem
        self.count = 0  # num of elems
        self.lock = threading.Lock()
    
    def put(self, x):
        with self.lock:
            if self.count == len(self.data):
                return False
            tail = (self.head + self.count) % len(self.data)
            self.data[tail] = x
            self.count += 1
            return True

    def get(self):
        with self.lock:
            if self.count == 0:
                return None
            x = self.data[self.head]
            self.head = (self.head + 1) % len(self.data)
            self.count -= 1
            return x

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

# overwrite the oldest when full -> write at tail, move head forward
# acg of last n -> keep a running sum: add new and subtract old
# blocking put/get -> threading.condition, wait in while loop, notify on change
# lock in python -> count += 1 is several bytecodes, GIL could swtich
# one writer/reader no lock -> each side write on its own idx (SPSC ring)
