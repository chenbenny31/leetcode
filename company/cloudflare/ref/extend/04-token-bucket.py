# 04 · Token Bucket Rate Limiter (extends must/03, Medium) — dict + lazy refill
# not a reported problem: one report says "a rate-limit style method"; the token
# bucket is the other standard limiter, with a different technique from must/03
# each client has a bucket of capacity burst (starts full), refilled by rate tokens per
# second. Times are whole seconds, nondecreasing. allow(client, t) refills the bucket
# for the time passed, then takes one token if there is one
#
# clarify:
# a new client -> starts with a full bucket
# refill -> capped at burst; idle time does not pile up tokens
# time -> whole seconds, nondecreasing (ask about milliseconds)
# clients -> independent buckets

import threading
from collections import defaultdict, deque


# core idea: no timer; on each request add (t - last) * rate tokens, capped at burst
# T: O(1) per request, S: O(clients)
class TokenLimiter:
    def __init__(self, burst, rate):
        # bucket capacity
        self.burst = burst
        # tokens added per second
        self.rate = rate
        # buckets[client] = [tokens left, time of the last refill]
        self.buckets = {}

    def allow(self, client, t):
        if client not in self.buckets:
            self.buckets[client] = [self.burst, t]
        bucket = self.buckets[client]
        bucket[0] = min(self.burst, bucket[0] + (t - bucket[1]) * self.rate)
        bucket[1] = t
        if bucket[0] == 0:
            return False
        bucket[0] -= 1
        return True


# ==================== follow-up 1 ====================
# milliseconds, rate per second -> keep tokens as a float, or count in milli-tokens

# times in ms, rate in tokens per second; tokens counted in thousandths stay ints:
# rate tokens / s = rate milli-tokens / ms
class MsTokenLimiter:
    def __init__(self, burst, rate):
        self.burst = burst
        self.rate = rate
        # buckets[client] = [milli-tokens left, ms of the last refill]
        self.buckets = {}

    def allow(self, client, t_ms):
        if client not in self.buckets:
            self.buckets[client] = [self.burst * 1000, t_ms]
        bucket = self.buckets[client]
        refill = (t_ms - bucket[1]) * self.rate
        bucket[0] = min(self.burst * 1000, bucket[0] + refill)
        bucket[1] = t_ms
        if bucket[0] < 1000:
            return False
        bucket[0] -= 1000
        return True


# ==================== follow-up 2 ====================
# millions of idle clients -> a bucket idle >= burst / rate s is full: delete it

class CleanTokenLimiter(TokenLimiter):
    # a bucket idle for burst / rate seconds is full again, the same as a new one, so
    # deleting it changes nothing; run every so often, O(clients)
    def cleanup(self, t):
        full_after = self.burst / self.rate
        for client in list(self.buckets):
            if t - self.buckets[client][1] >= full_after:
                del self.buckets[client]


# ==================== follow-up 3 ====================
# leaky bucket -> a queue drained at a fixed rate; smooths bursts instead of allowing

# requests wait in a queue of size capacity that drains at rate per second; allow =
# the request got a place. Output is smooth: no burst goes through at once
class LeakyBucket:
    def __init__(self, capacity, rate):
        self.capacity = capacity
        self.rate = rate
        # water = requests still waiting in the queue
        self.water = 0
        # time of the last drain
        self.last = 0

    def allow(self, t):
        self.water = max(0, self.water - (t - self.last) * self.rate)
        self.last = t
        if self.water + 1 > self.capacity:
            return False
        self.water += 1
        return True


# ==================== follow-up 4 ====================
# sliding window log / counter -> must/03; exact, but O(limit) memory per key

# exact count of the last `window` seconds, (t - window, t]; O(limit) memory per client
class SlidingLogLimiter:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        # log[client] = times of its accepted requests inside the window, oldest first
        self.log = defaultdict(deque)

    def allow(self, client, t):
        times = self.log[client]
        while times and times[0] <= t - self.window:
            times.popleft()
        if len(times) >= self.limit:
            return False
        times.append(t)
        return True


# ==================== follow-up 5 ====================
# several threads -> one lock, or one lock per bucket

# one lock for all buckets; a lock per bucket lets clients run in parallel, but adding
# a new client to the dict still needs the big lock
class LockedTokenLimiter(TokenLimiter):
    def __init__(self, burst, rate):
        super().__init__(burst, rate)
        self.lock = threading.Lock()

    def allow(self, client, t):
        with self.lock:
            return super().allow(client, t)


# ==================== tests ====================


def test(label, burst, rate, calls, want):
    limiter = TokenLimiter(burst, rate)
    got = []
    for client, t in calls:
        got.append(limiter.allow(client, t))
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = "10.0.0.1"
    b = "10.0.0.2"
    test("starts-full", 1, 1, [(a, 5)], [True])
    test("burst-then-deny", 2, 1, [(a, 0), (a, 0), (a, 0)], [True, True, False])
    test("refill-one", 1, 1, [(a, 0), (a, 0), (a, 1)], [True, False, True])
    test("refill-rate", 1, 2, [(a, 0), (a, 0), (a, 1), (a, 1)],
         [True, False, True, False])
    test("refill-capped", 2, 1, [(a, 0), (a, 0), (a, 9), (a, 9), (a, 9)],
         [True, True, True, True, False])
    test("per-client", 1, 1, [(a, 0), (a, 0), (b, 0)], [True, False, True])


main()

# follow-up:
# 1. milliseconds, rate per second -> keep tokens as a float, or count in milli-tokens
# 2. millions of idle clients -> a bucket idle >= burst / rate s is full: delete it
# 3. leaky bucket -> a queue drained at a fixed rate; smooths bursts instead of allowing
# 4. sliding window log / counter -> must/03; exact, but O(limit) memory per key
# 5. several threads -> one lock, or one lock per bucket
