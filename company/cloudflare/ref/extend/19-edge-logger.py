# 19 · Edge Logger (Cloudflare tag, LC 359 variant, Easy) — expiring set
# Allow the first copy of a message per tenant and suppress repeats for 10 seconds.
# Return True if the edge should log this event. Drop expired keys from memory.
#
# clarify:
# timestamps -> nondecreasing integer seconds, ties allowed
# boundary -> a message accepted at t is eligible again at t + 10
# rejected repeats -> never extend the cooldown
# tenant -> practice extension, use a single tenant for LC 359

from collections import deque

WINDOW = 10


# core idea: queue accepted keys by expiry. Each key appears at most once while active.
# T: O(1) amortized per call, S: O(k) for k active tenant / message pairs
class EdgeLogger:
    def __init__(self):
        self.active = set()
        # pending holds (expiry, key) for accepted messages only
        self.pending = deque()

    def allow(self, now, tenant, message):
        while self.pending and self.pending[0][0] <= now:
            _, key = self.pending.popleft()
            self.active.remove(key)

        key = (tenant, message)
        if key in self.active:
            return False
        self.active.add(key)
        self.pending.append((now + WINDOW, key))
        return True


def main():
    log = EdgeLogger()
    print("first-true", log.allow(0, "a", "timeout"))
    print("repeat-false", log.allow(0, "a", "timeout"))
    print("tenant-true", log.allow(0, "b", "timeout"))
    print("message-true", log.allow(1, "a", "reset"))
    print("early-false", log.allow(9, "a", "timeout"))
    print("boundary-true", log.allow(10, "a", "timeout"))
    print("still-live-false", log.allow(10, "a", "reset"))
    print("idle-true", log.allow(99, "b", "timeout"))
    print("one-active", len(log.active))


main()

# follow-up:
# 1. per-key cooldown -> min-heap by expiry, a later acceptance can expire first
# 2. allow n repeats -> count per key, decrement for every expired queue entry
# 3. concurrent writers -> protect expiry, membership check and insert with one lock
