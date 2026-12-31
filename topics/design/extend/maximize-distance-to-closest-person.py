# problem:
# LC 849 Maximize Distance to Closest Person
# Choose an empty seat maximizing nearest occupied distance

# clarify:
# input -> contains occupied and empty seats

# design:
# one scan: end gaps whole, inner gaps half


# seats[i] = 1 if taken; at least one taken and one free
# T: O(n), S: O(1)
def max_dist_to_closest(seats):
    # the last taken seat so far
    prev = -1
    best = 0
    for i in range(len(seats)):
        if seats[i] == 1:
            if prev == -1:
                best = i
            else:
                best = max(best, (i - prev) // 2)
            prev = i
    return max(best, len(seats) - 1 - prev)


def test(label, seats, want):
    ok = max_dist_to_closest(seats) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("edge", [1, 0, 0], 2)
    test("gap", [1, 0, 1], 1)


main()


# follow-up:
# 1. return position -> record best gap midpoint or endpoint
# 2. related problem -> design/must/exam-room.py
