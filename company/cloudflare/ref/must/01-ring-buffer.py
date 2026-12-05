# 01 · Thread-Safe Circular Queue (Cloudflare, reported, Medium) — ring buffer + lock
# fixed capacity; put(x) adds at the tail and returns False when full; get() removes
# the oldest and returns None when empty; size(); safe to call from several threads
# (reported as "a live ring buffer" and "a thread-safe circular queue with unit tests")
#
# clarify:
# full -> reject the new value (overwrite the oldest is follow-up 1)
# empty get -> None, no blocking (blocking is follow-up 3)
# capacity >= 1 -> % capacity is safe
# None as a value -> not allowed, it means "empty"

import threading


# core idea: fixed list + head + count; the tail is (head + count) % capacity; one lock
# T: O(1) per op, S: O(capacity)
class RingQueue:
    def __init__(self, capacity):
        # data[(head + i) % capacity] = i-th oldest element
        self.data = [None] * capacity
        # idx of the oldest element
        self.head = 0
        # num of stored elements
        self.count = 0
        # guards data, head and count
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

# follow-up:
# 1. overwrite the oldest when full (last n samples) -> write at tail, move head forward
# 2. average of the last n -> keep a running sum: add the new value, subtract the old
# 3. blocking put / get -> threading.Condition; wait in a while loop, notify on change
# 4. why a lock in Python at all -> count += 1 is several bytecodes; the GIL can switch
# 5. one writer, one reader, no lock -> each side only writes its own idx (SPSC ring)
