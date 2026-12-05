# 04 · Token Bucket Rate Limiter (Cloudflare, reported, Medium) — dict + lazy refill
# each client has a bucket of capacity burst (starts full), refilled by rate tokens per
# second. Times are whole seconds, nondecreasing. allow(client, t) refills the bucket
# for the time passed, then takes one token if there is one
#
# clarify:
# a new client -> starts with a full bucket
# refill -> capped at burst; idle time does not pile up tokens
# time -> whole seconds, nondecreasing (ask about milliseconds)
# clients -> independent buckets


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
