# 11 · Design Hit Counter (Cloudflare onsite coding, 2025) — LC 362
# hit(t) records one hit at second t; get_hits(t) returns the hits in the last 300
# seconds, i.e. with a timestamp in (t - 300, t]. Calls arrive in time order
#
# clarify:
# window edge -> a hit at t - 300 is out, a hit at t - 299 is in
# several hits in one second -> each one counts
# calls in time order -> yes, timestamps never go down (follow-up 3 if they can)
# get_hits before any hit -> 0

from collections import deque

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
