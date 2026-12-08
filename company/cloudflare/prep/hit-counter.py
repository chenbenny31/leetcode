"""
clarify:
    window edge -> t - window is out
    allow multi hit at same time
"""

from collections import deque

WIN_SIZE = 300

class HitCounter:
    def __init__(self):
        self.hits = deque()  # timestamps still in window, lazy-update, oldest first

    def hit(self, t):
        self.hits.append(t)

    def get_hits(self, t):
        while self.hits and self.hits[0] <= t - WIN_SIZE:
            self.hits.popleft()
        return len(self.hits)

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

