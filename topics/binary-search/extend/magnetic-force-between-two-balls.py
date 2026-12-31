# problem:
# LC 1552 Magnetic Force Between Two Balls
# Place m balls to maximize the minimum pairwise distance

# clarify:
# positions -> distinct

# design:
# last feasible, round mid up and keep it if feasible


# place m balls at sorted positions so the closest pair is as far apart as possible
# T: O(n*log(n)+n*log(span)), S: O(n)
def max_min_gap(positions, m):
    positions = sorted(positions)
    lo = 1
    hi = positions[-1] - positions[0]
    while lo < hi:
        # round up, or lo = mid would loop forever on hi = lo + 1
        mid = (lo + hi + 1) // 2
        placed = 1
        last = positions[0]
        for pos in positions:
            if pos - last >= mid:
                placed += 1
                last = pos
        if placed >= m:
            lo = mid
        else:
            hi = mid - 1
    return lo


def test(label, positions, m, want):
    ok = max_min_gap(positions, m) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("endpoints", [1, 4, 6], 2, 5)
    test("all", [1, 4, 6], 3, 2)


main()


# follow-up:
# 1. recover placement -> repeat greedy scan with final gap
# 2. related problem -> binary-search/must/koko-bananas.py
