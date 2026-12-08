# 11 · Design Hit Counter (Cloudflare onsite coding, 2025) — LC 362
# hit(t) records a hit at second t; get_hits(t) returns the hits in the past 300
# seconds, i.e. with a timestamp in (t - 300, t]. Calls come in time order. In the
# report the candidate first missed a test case, then fixed it
#
# clarify:
# window edge -> a hit at t - 300 is out, a hit at t - 299 is in
# several hits in one second -> each one counts
# calls in time order -> yes (the LC statement says so)

from collections import deque

WINDOW = 300


# core idea: a queue of hit times; drop the ones older than the window from the left
# T: amortized O(1) per call, S: O(hits in the window)
class HitCounter:
    def __init__(self):
        # hits = timestamps of the hits still in the window, oldest first
        self.hits = deque()

    def hit(self, t):
        self.hits.append(t)

    def get_hits(self, t):
        while self.hits and self.hits[0] <= t - WINDOW:
            self.hits.popleft()
        return len(self.hits)


# ==================== follow-up 1 ====================
# fixed memory, many hits per second -> 300 buckets: times[t % 300], counts[t % 300]

# memory stays O(300) however many hits come in; a slot is reset when a new second
# lands in it. T: O(1) hit, O(300) get_hits, S: O(300)
class BucketHitCounter:
    def __init__(self):
        # times[slot] = the second last counted in that slot; counts[slot] = its hits
        self.times = [0] * WINDOW
        self.counts = [0] * WINDOW

    def hit(self, t):
        slot = t % WINDOW
        if self.times[slot] != t:
            self.times[slot] = t
            self.counts[slot] = 0
        self.counts[slot] += 1

    def get_hits(self, t):
        total = 0
        for slot in range(WINDOW):
            if t - self.times[slot] < WINDOW:
                total += self.counts[slot]
        return total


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
    check("same-second-counts-each", burst.get_hits(5) == 2)
    check("same-second-expires-together", burst.get_hits(305) == 0)


main()

# follow-up (LC 362's own; the report says follow-ups were asked but not which):
# 1. many hits per second -> 300 buckets: times[t % 300], cnt[t % 300]; O(300) memory
