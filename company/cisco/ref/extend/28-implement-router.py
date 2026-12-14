# 28 · Implement Router (Cisco tag, LC 3508, Medium) — FIFO + timestamp index
# Add (source, destination, timestamp) unless already buffered. Return success.
# A successful add at capacity evicts the oldest packet. Forward removes and returns
# the oldest as a list or []. Count buffered packets to a destination in [start, end].
#
# clarify:
# arrivals -> nondecreasing timestamps, ties in insertion order
# duplicates -> compare all three fields before evicting, allow reuse after removal
# memoryLimit -> positive packet capacity, keep auxiliary storage bounded too

from collections import deque


# First idx with time >= target among the active entries.
def lower_bound(times, first, target):
    lo = first
    hi = len(times)
    while lo < hi:
        mid = (lo + hi) // 2
        if times[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


# core idea: FIFO removal also drops the first active timestamp for that destination.
# T: O(1) amortized add / forward, O(log(n + 1)) count, S: O(n) for capacity n
class Router:
    def __init__(self, memoryLimit):
        self.limit = memoryLimit
        self.queue = deque()
        self.buffered = set()
        # times[dest] holds sorted timestamps, first[dest] skips removed entries
        self.times = {}
        self.first = {}

    def addPacket(self, source, destination, timestamp):
        packet = (source, destination, timestamp)
        if packet in self.buffered:
            return False
        if len(self.queue) == self.limit:
            self.forwardPacket()

        self.queue.append(packet)
        self.buffered.add(packet)
        if destination not in self.times:
            self.times[destination] = []
            self.first[destination] = 0
        self.times[destination].append(timestamp)
        return True

    def forwardPacket(self):
        if not self.queue:
            return []
        packet = self.queue.popleft()
        self.buffered.remove(packet)
        dest = packet[1]
        times = self.times[dest]
        self.first[dest] += 1
        start = self.first[dest]
        if start == len(times):
            del self.times[dest]
            del self.first[dest]

        elif 2 * start >= len(times):
            # Each removed entry pays for at most one surviving entry.
            active = []
            for i in range(start, len(times)):
                active.append(times[i])
            self.times[dest] = active
            self.first[dest] = 0
        return list(packet)

    def getCount(self, destination, startTime, endTime):
        if destination not in self.times:
            return 0
        times = self.times[destination]
        start = self.first[destination]
        lo = lower_bound(times, start, startTime)
        hi = lower_bound(times, start, endTime + 1)
        return hi - lo


def main():
    router = Router(3)
    print("empty", router.forwardPacket())
    print("add-true", router.addPacket(1, 7, 4))
    print("tie-true", router.addPacket(2, 7, 4))
    print("third-true", router.addPacket(3, 7, 5))
    print("duplicate-false", router.addPacket(1, 7, 4))
    print("equal-2", router.getCount(7, 4, 4))
    print("evict-true", router.addPacket(1, 8, 5))
    print("range-2", router.getCount(7, 4, 5))
    print("oldest-2-7-4", router.forwardPacket())
    print("compacted-1", router.getCount(7, 5, 5))
    print("last-3-7-5", router.forwardPacket())
    print("absent-0", router.getCount(7, 4, 5))
    print("other-1-8-5", router.forwardPacket())
    print("reuse-true", router.addPacket(1, 8, 5))


main()

# follow-up:
# 1. fixed packet storage -> replace the FIFO with a ring buffer and head + count
# 2. out-of-order timestamps -> keep FIFO order and a rank tree per destination
# 3. per-source counts -> key both index maps by (source, destination)
