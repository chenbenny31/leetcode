# 12 · Times With No Signal (Meraki new-grad phone 2024-11, Medium) — merge, report gaps
# each switch is on during one [start, end] interval; report every stretch of [lo, hi]
# during which no switch is on, as [start, end] gaps in time order
# (statement reconstructed from a one-line report; the round added two follow-ups)
#
# clarify:
# time -> continuous; [0, 2] and [2, 5] touch, so there is no gap between them
# overlapping or nested intervals -> count once (same as merging them)
# input order -> any; sort by start
# intervals outside [lo, hi] -> clipped to the range
# no intervals -> the whole range is one gap


# core idea: sort by start and keep the covered end; a start beyond it opens a gap
# T: O(n log n), S: O(n)
def no_signal(intervals, lo, hi):
    gaps = []
    # everything before covered already has a signal or a reported gap
    covered = lo
    for start, end in sorted(intervals):
        if covered >= hi:
            break
        if start > covered:
            gaps.append([covered, min(start, hi)])
        covered = max(covered, end)
    if covered < hi:
        gaps.append([covered, hi])
    return gaps


def test(label, intervals, lo, hi, want):
    ok = no_signal(intervals, lo, hi) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-intervals", [], 0, 5, [[0, 5]])
    test("full-cover", [[0, 5]], 0, 5, [])
    test("middle-gap", [[0, 1], [3, 5]], 0, 5, [[1, 3]])
    test("both-ends", [[1, 4]], 0, 5, [[0, 1], [4, 5]])
    test("overlap", [[1, 5], [2, 4]], 0, 6, [[0, 1], [5, 6]])
    test("nested-shorter-end", [[0, 4], [1, 2]], 0, 5, [[4, 5]])
    test("touching", [[0, 2], [2, 5]], 0, 5, [])
    test("unsorted", [[3, 5], [0, 1]], 0, 5, [[1, 3]])
    test("outside-range", [[-3, -1], [7, 9]], 0, 5, [[0, 5]])
    test("starts-past-hi", [[1, 2], [8, 9]], 0, 5, [[0, 1], [2, 5]])


main()

# follow-up:
# 1. integer time points, inclusive ends -> gap = [covered + 1, start - 1] if not empty
# 2. total time with no signal -> add up end - start over the gaps
# 3. need at least k switches on -> sweep: +1 at start, -1 at end; gaps where count < k
# 4. intervals arrive one by one -> sorted list of merged ranges, bisect + merge neighbors
# 5. only merge (LC 56) -> select/py/must/11-intervals-greedy/01-merge-intervals
