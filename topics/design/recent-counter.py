# problem:
# LC 933 Number of Recent Calls (Easy)
# ping(t) records a request at millisecond t and returns how many requests fall in
# [t - 3000, t]

# clarify:
# t order -> strictly increasing (LC)
# window -> both ends inclusive, t - 3000 still counts
# first ping -> 1

# design:
# sliding window queue
# queue of ping times; pop the ones older than t - 3000


from collections import deque


# T: O(1) amortized per ping, S: O(pings in the window)
class RecentCounter:
    def __init__(self):
        self.times = deque()

    def ping(self, t):
        self.times.append(t)
        while self.times[0] < t - 3000:
            self.times.popleft()
        return len(self.times)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    counter = RecentCounter()
    test("first", counter.ping(2), 1)
    test("inclusive", counter.ping(3002), 2)
    test("expired", counter.ping(3003), 2)


main()


# follow-up:
# 1. arbitrary past queries -> binary search a sorted history
# 2. per-user counts -> separate deque per user
