# problem:
# LC 630 Course Schedule III (Hard)
# courses are {duration, lastDay}, taken one at a time; return how many can finish by
# their lastDay

# clarify:
# duration > lastDay -> that course is never counted
# finishing exactly on lastDay -> allowed
# equal deadlines -> any order
# input order -> any; sort a copy by deadline

# design:
# sort by deadline + max-heap
# take courses by deadline; on overshoot drop the longest one taken so far


from heapq import heappop, heappush


# T: O(n log n), S: O(n)
def schedule_course(courses):
    heap = []
    time = 0
    for duration, deadline in sorted(courses, key=lambda x: x[1]):
        time += duration
        heappush(heap, -duration)
        if time > deadline:
            time += heappop(heap)
    return len(heap)


def test(label, courses, want):
    got = schedule_course(courses)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("all-fit", [[2, 5], [1, 2]], 2)
    test("evict-earlier", [[5, 5], [2, 6], [2, 6]], 2)
    test("too-long", [[5, 3]], 0)


main()


# follow-up:
# 1. recover schedule -> heap entries include original course indices
# 2. weighted courses -> DP by total duration
