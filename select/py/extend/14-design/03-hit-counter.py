# LC 362 Design Hit Counter (Medium) — sliding window queue
# hit(timestamp) records a hit; getHits(timestamp) = hits in (timestamp - 300, timestamp]
# timestamps are seconds, never decrease
#
# clarify:
# hit exactly 300 s back -> out of the window
# many hits in one second -> one queue entry each; buckets -> follow-up
# timestamps monotonic across hit and getHits -> evict from the front only
# concurrency -> single-threaded here; follow-up

import threading
from collections import deque

WINDOW = 300


# core idea: queue of hit times; pop everything >= 300 s old
# T: O(1) amortized per op (each hit is popped once), S: O(hits in window)
class HitCounter:
    def __init__(self):
        # timestamps of the hits still in the window, oldest at the front
        self.q = deque()

    def evict(self, timestamp):
        while self.q and self.q[0] <= timestamp - WINDOW:
            self.q.popleft()

    def hit(self, timestamp):
        self.q.append(timestamp)
        self.evict(timestamp)

    def getHits(self, timestamp):
        self.evict(timestamp)
        return len(self.q)


# ==================== follow-up 1 ====================
# many hits per second -> 300 circular buckets (second, cnt) at timestamp % 300

# T: O(1) hit, O(300) getHits, S: O(300)
class BucketHitCounter:
    def __init__(self):
        # times[slot] = the second this bucket counts, counts[slot] = its num of hits
        self.times = [0] * WINDOW
        self.counts = [0] * WINDOW

    def hit(self, timestamp):
        slot = timestamp % WINDOW
        if self.times[slot] == timestamp:
            self.counts[slot] += 1
        elif self.times[slot] < timestamp:
            # the bucket is at least 300 s old: reuse it
            self.times[slot] = timestamp
            self.counts[slot] = 1
        # else: a late hit older than the window, dropped

    def getHits(self, timestamp):
        total = 0
        for slot in range(WINDOW):
            if timestamp - WINDOW < self.times[slot] <= timestamp:
                total += self.counts[slot]
        return total


# ==================== follow-up 2 ====================
# concurrent hits -> one lock per counter; getHits takes it too (it evicts)

class ThreadSafeHitCounter(HitCounter):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def hit(self, timestamp):
        with self.lock:
            super().hit(timestamp)

    def getHits(self, timestamp):
        with self.lock:
            return super().getHits(timestamp)


# ==================== follow-up 4 ====================
# rate limit of cap hits per window per user -> a queue per user, reject when full

class RateLimiter:
    def __init__(self, cap, window):
        self.cap = cap
        self.window = window
        # queues[user] = times of the accepted hits still in the window
        self.queues = {}

    def allow(self, user, timestamp):
        if user not in self.queues:
            self.queues[user] = deque()
        q = self.queues[user]
        while q and q[0] <= timestamp - self.window:
            q.popleft()
        if len(q) >= self.cap:
            return False
        q.append(timestamp)
        return True


# ==================== tests ====================


def test(label, hits, now, want):
    counter = HitCounter()
    for time in hits:
        counter.hit(time)
    ok = counter.getHits(now) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("same-second", [5, 5, 5], 5, 3)
    test("edge-300", [1, 2, 3, 300], 300, 4)
    test("first-expires", [1, 2, 3, 300], 301, 3)
    test("all-expired", [1, 2], 1000, 0)


main()

# follow-up:
# 1. many hits per second -> 300 circular buckets (second, cnt) at timestamp % 300
# 2. concurrent hits -> one lock per counter; getHits takes it too (it evicts)
# 3. out-of-order timestamps -> buckets still work while the delay < window
# 4. rate limit of cap hits per window per user -> a queue per user, reject when full
