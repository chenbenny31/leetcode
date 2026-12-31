# problem:
# LC 1396 Design Underground System (Medium)
# record check-ins and check-outs; getAverageTime(start, end) is the average duration
# of completed start-to-end trips (directional)

# clarify:
# start -> end and end -> start -> counted apart
# route with no finished trip -> excluded by the problem
# checkOut without checkIn -> not expected (LC)
# station names -> letters and digits (LC), so '>' in the route key is unambiguous
# same customer again -> fine after checking out

# design:
# two hash maps
# map id -> open check-in, map route -> (total time, trips); divide on query


# T: O(len of names) average per call, S: O(open trips + routes)
class UndergroundSystem:
    def __init__(self):
        self.active = {}
        self.stats = {}

    def checkIn(self, rider, station, t):
        self.active[rider] = (station, t)

    def checkOut(self, rider, station, t):
        start, time = self.active.pop(rider)
        route = (start, station)
        total, count = self.stats.get(route, (0, 0))
        self.stats[route] = (total + t - time, count + 1)

    def getAverageTime(self, start, end):
        total, count = self.stats[(start, end)]
        return total / count


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    system = UndergroundSystem()
    system.checkIn(1, "A", 1)
    system.checkOut(1, "B", 4)
    test("first", system.getAverageTime('A', 'B'), 3)
    system.checkIn(2, "A", 5)
    system.checkOut(2, "B", 10)
    test("average", system.getAverageTime('A', 'B'), 4)


main()


# follow-up:
# 1. rolling average -> queue completed trips per route
# 2. variance -> keep a sum of squared durations
