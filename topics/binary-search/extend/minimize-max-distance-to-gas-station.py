# problem:
# LC 774 Minimize Max Distance to Gas Station
# Place k extra stations to minimize the largest adjacent gap

# clarify:
# positions -> sorted, fractional additions allowed

# design:
# no + 1 / - 1; halve ~100 times with lo = mid / hi = mid


# LC 774: add k stations so the largest gap is smallest
# T: O(100*n), S: O(1)
def min_max_station_gap(stations, k):
    lo = 0.0
    hi = float(stations[-1] - stations[0])
    for _ in range(100):
        mid = (lo + hi) / 2
        if mid == 0:
            break
        # stations to add so that no gap is above mid
        added = 0
        for i in range(1, len(stations)):
            gap = stations[i] - stations[i - 1]
            added += int(gap / mid)
        if added > k:
            lo = mid
        else:
            hi = mid
    return hi


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("split", abs(min_max_station_gap([0, 10], 1) - 5) < 1e-05, True)
    test("precision", round(min_max_station_gap([0, 3, 9], 2), 5), 3)


main()


# follow-up:
# 1. small k -> heap of current maximum divided gaps
# 2. related problem -> binary-search/must/koko-bananas.py
