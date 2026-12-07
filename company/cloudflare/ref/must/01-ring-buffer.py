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


# ==================== follow-up 1 ====================
# overwrite the oldest when full (last n samples) -> write at tail, move head forward

# only put changes: a full queue overwrites its oldest value instead of rejecting
class OverwriteRing(RingQueue):
    def put(self, x):
        with self.lock:
            n = len(self.data)
            # when full, the tail slot is the head slot: the oldest value is replaced
            tail = (self.head + self.count) % n
            self.data[tail] = x
            if self.count == n:
                self.head = (self.head + 1) % n
            else:
                self.count += 1
            return True


# ==================== follow-up 2 ====================
# average of the last n -> keep a running sum: add the new value, subtract the old

# average of the last n values; the running sum makes each add O(1)
class MovingAverage:
    def __init__(self, n):
        # data[i % n] = the i-th value added, while it is one of the last n
        self.data = [0] * n
        # num of values ever added
        self.seen = 0
        # sum of the values in data
        self.total = 0

    def add(self, x):
        idx = self.seen % len(self.data)
        # the slot holds the value leaving the window (0 before the window is full)
        self.total -= self.data[idx]
        self.data[idx] = x
        self.total += x
        self.seen += 1
        return self.total / min(self.seen, len(self.data))


# ==================== follow-up 3 ====================
# blocking put / get -> threading.Condition; wait in a while loop, notify on change

# put waits while full, get waits while empty
class BlockingRing:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.head = 0
        self.count = 0
        self.lock = threading.Lock()
        # both conditions share the lock, so one lock still guards all the state
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    def put(self, x):
        with self.not_full:
            # a loop, not an if: another thread may take the slot before this one runs
            while self.count == len(self.data):
                self.not_full.wait()
            tail = (self.head + self.count) % len(self.data)
            self.data[tail] = x
            self.count += 1
            self.not_empty.notify()

    def get(self):
        with self.not_empty:
            while self.count == 0:
                self.not_empty.wait()
            x = self.data[self.head]
            self.head = (self.head + 1) % len(self.data)
            self.count -= 1
            self.not_full.notify()
            return x


# ==================== follow-up 5 ====================
# one writer, one reader, no lock -> each side only writes its own idx (SPSC ring)

# one producer thread calls put, one consumer thread calls get; no lock, because each
# idx has one writer. In C / C++ the two idx must be atomics (release on write,
# acquire on read); in Python the GIL makes each assignment atomic
class SpscRing:
    def __init__(self, capacity):
        # one slot stays empty, so head == tail means empty
        self.data = [None] * (capacity + 1)
        # next slot to read; written only by the consumer
        self.head = 0
        # next slot to write; written only by the producer
        self.tail = 0

    def put(self, x):
        nxt = (self.tail + 1) % len(self.data)
        if nxt == self.head:
            return False
        self.data[self.tail] = x
        # move tail after the write, so the consumer never reads an unwritten slot
        self.tail = nxt
        return True

    def get(self):
        if self.head == self.tail:
            return None
        x = self.data[self.head]
        self.head = (self.head + 1) % len(self.data)
        return x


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

# follow-up:
# 1. overwrite the oldest when full (last n samples) -> write at tail, move head forward
# 2. average of the last n -> keep a running sum: add the new value, subtract the old
# 3. blocking put / get -> threading.Condition; wait in a while loop, notify on change
# 4. why a lock in Python at all -> count += 1 is several bytecodes; the GIL can switch
# 5. one writer, one reader, no lock -> each side only writes its own idx (SPSC ring)
