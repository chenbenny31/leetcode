# 11 · Design Hit Counter (Cloudflare onsite coding, 2025) — LC 362
# hit(t) records one hit at second t; get_hits(t) returns the hits in the last 300
# seconds, i.e. with a timestamp in (t - 300, t]. Calls arrive in time order
#
# clarify:
# window edge -> a hit at t - 300 is out, a hit at t - 299 is in
# several hits in one second -> each one counts
# calls in time order -> yes, timestamps never go down (follow-up 3 if they can)
# get_hits before any hit -> 0

import threading
from collections import defaultdict, deque

WINDOW = 300


# core idea: one deque entry per second holding a count, plus a running total; old
# seconds leave from the left
# T: hit / get_hits O(1) amortized, S: O(WINDOW)
class HitCounter:
    def __init__(self):
        # hits = [second, num of hits in that second], oldest first
        self.hits = deque()
        # total = sum of the counts in hits
        self.total = 0

    # drops the seconds that left the window ending at t
    def expire(self, t):
        while self.hits and self.hits[0][0] <= t - WINDOW:
            self.total -= self.hits[0][1]
            self.hits.popleft()

    def hit(self, t):
        self.expire(t)
        if self.hits and self.hits[-1][0] == t:
            self.hits[-1][1] += 1
        else:
            self.hits.append([t, 1])
        self.total += 1

    def get_hits(self, t):
        self.expire(t)
        return self.total


# ==================== follow-up 1 ====================
# fixed memory -> two lists of 300: times[t % 300], cnt[t % 300]; reset on a new t

# fixed memory: slot t % WINDOW holds the hits of second t; a slot still holding an
# older second is reset first. Also handles late hits (follow-up 3)
# T: hit O(1), get_hits O(WINDOW), S: O(WINDOW)
class BucketHitCounter:
    def __init__(self):
        # times[i] = second stored in slot i; counts[i] = hits in that second
        self.times = [0] * WINDOW
        self.counts = [0] * WINDOW

    def hit(self, t):
        i = t % WINDOW
        # 300+ seconds late: the slot already holds a newer second, and the hit is
        # outside every future window anyway
        if self.times[i] > t:
            return
        if self.times[i] != t:
            self.times[i] = t
            self.counts[i] = 0
        self.counts[i] += 1

    def get_hits(self, t):
        total = 0
        for i in range(WINDOW):
            if 0 <= t - self.times[i] < WINDOW:
                total += self.counts[i]
        return total


# ==================== follow-up 2 ====================
# thread-safe -> one lock around hit and get_hits

class ThreadSafeHitCounter(HitCounter):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def hit(self, t):
        with self.lock:
            super().hit(t)

    # get_hits also changes state (it expires old seconds), so it takes the lock too
    def get_hits(self, t):
        with self.lock:
            return super().get_hits(t)


# ==================== follow-up 4 ====================
# window as a parameter -> WINDOW becomes a field set in __init__

class WindowHitCounter(HitCounter):
    def __init__(self, window):
        super().__init__()
        self.window = window

    # the only method that reads the window
    def expire(self, t):
        while self.hits and self.hits[0][0] <= t - self.window:
            self.total -= self.hits[0][1]
            self.hits.popleft()


# ==================== follow-up 5 ====================
# many servers -> each keeps per-second counts; sum them on read, approximate is fine

# each server counts its own hits; a read sums them. Shipped over the network the
# counts lag a little, which is fine for a dashboard or a soft limit
def total_hits(counters, t):
    total = 0
    for counter in counters:
        total += counter.get_hits(t)
    return total


# ==================== follow-up 6 ====================
# hits per key (rate limit) -> dict key -> HitCounter; that is must/03

class KeyedHitCounter:
    def __init__(self):
        # counters[key] = HitCounter of that client ip / url
        self.counters = defaultdict(HitCounter)

    def hit(self, key, t):
        self.counters[key].hit(t)

    def get_hits(self, key, t):
        if key not in self.counters:
            return 0
        return self.counters[key].get_hits(t)

    # a rate limiter: allowed if fewer than limit hits in the window, then recorded
    def allow(self, key, t, limit):
        if self.get_hits(key, t) >= limit:
            return False
        self.hit(key, t)
        return True


# ==================== tests ====================


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    counter = HitCounter()
    check("no-hits-yet", counter.get_hits(1) == 0)
    counter.hit(1)
    counter.hit(2)
    counter.hit(3)
    check("three-hits", counter.get_hits(4) == 3)
    counter.hit(300)
    check("hit-at-1-still-in-at-300", counter.get_hits(300) == 4)
    check("hit-at-1-out-at-301", counter.get_hits(301) == 3)

    burst = HitCounter()
    burst.hit(5)
    burst.hit(5)
    burst.hit(5)
    check("same-second-counts-each", burst.get_hits(5) == 3)
    check("same-second-one-entry", len(burst.hits) == 1)
    check("same-second-expires-together", burst.get_hits(305) == 0)

    gap = HitCounter()
    gap.hit(1)
    gap.hit(1000)
    check("long-gap-drops-old", gap.get_hits(1000) == 1)


main()

# follow-up:
# 1. fixed memory -> two lists of 300: times[t % 300], cnt[t % 300]; reset on a new t
# 2. thread-safe -> one lock around hit and get_hits
# 3. late timestamps -> the t % 300 buckets still work while lateness < 300
# 4. window as a parameter -> WINDOW becomes a field set in __init__
# 5. many servers -> each keeps per-second counts; sum them on read, approximate is fine
# 6. hits per key (rate limit) -> dict key -> HitCounter; that is must/03
