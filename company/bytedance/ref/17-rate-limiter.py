# 17 · Rate Limiter With Expiry (ByteDance AI Infra, xhs [4]) — sliding window log
# RateLimiter(limit, window). allow(key, now) returns True and records the request if
# key had fewer than `limit` allowed requests in (now - window, now]; else False.
# Keys idle for a whole window must be freed, so memory does not grow with old keys.
#
# clarify:
# limit -> at least 1; window -> positive int seconds; now -> nondecreasing
# rejected requests -> not recorded, so they don't extend the block
# boundary -> a request exactly `window` ago has left the window
# core idea: per-key deque of stamps; keys ordered by last allowed stamp, so idle keys
# sit at the front and leave first.

from collections import OrderedDict, deque


class RateLimiter:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        # hits[key] = allowed stamps in the window, oldest first;
        # keys ordered by their last allowed stamp, oldest first
        self.hits = OrderedDict()

    # T: O(1) amortized (each stamp and key leaves once), S: O(keys * limit)
    def allow(self, key, now):
        self.drop_idle(now)
        if key not in self.hits:
            self.hits[key] = deque()
        stamps = self.hits[key]
        while stamps and stamps[0] <= now - self.window:
            stamps.popleft()
        if len(stamps) >= self.limit:
            return False
        stamps.append(now)
        self.hits.move_to_end(key)
        return True

    # A key whose newest stamp has left the window has nothing to remember.
    def drop_idle(self, now):
        while self.hits:
            key = next(iter(self.hits))
            stamps = self.hits[key]
            if stamps and stamps[-1] > now - self.window:
                break
            del self.hits[key]


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    limiter = RateLimiter(2, 10)
    first = limiter.allow("alice", 0)
    second = limiter.allow("alice", 1)
    check("under-limit", first and second)
    check("over-limit", not limiter.allow("alice", 2))
    check("other-key", limiter.allow("bob", 2))
    check("window-slides", limiter.allow("alice", 10))

    limiter = RateLimiter(1, 10)
    limiter.allow("alice", 0)
    limiter.allow("bob", 0)
    limiter.allow("carol", 100)
    check("idle-keys-freed", list(limiter.hits) == ["carol"])


main()

# follow-up:
# 1. O(limit) memory per key -> sliding window counter: two fixed buckets, weighted sum
# 2. allow short bursts -> token bucket per key: (tokens, last_time), refill on each call
# 3. many threads -> lock per key shard; across machines -> Redis INCR + EXPIRE per window
# 4. idle keys with no traffic at all -> background sweep on a timer calls drop_idle
