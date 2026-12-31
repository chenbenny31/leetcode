# problem:
# LC 853 Car Fleet (Medium)
# cars drive to target on a one-lane road without passing; a car that catches up joins
# the fleet ahead; count the fleets that reach target

# clarify:
# catching up exactly at target -> same fleet
# no cars -> return 0
# positions -> assumed distinct and below target
# speeds -> assumed > 0

# design:
# sort by position
# from the front car, a later arrival time starts a new fleet


# T: O(n log n), S: O(n)
def car_fleet(target, position, speed):
    fleets = 0
    latest = -1
    for pos, velocity in sorted(zip(position, speed), reverse=True):
        time = (target - pos) / velocity
        if time > latest:
            latest = time
            fleets += 1
    return fleets


def test(label, target, position, speed, want):
    got = car_fleet(target, position, speed)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("rear-catches-up", 10, [6, 8], [5, 1], 1)
    test("rear-too-slow", 10, [6, 8], [3, 2], 2)
    test("same-arrival-time", 10, [4, 8], [3, 1], 1)
    test("no-cars", 10, [], [], 0)


main()


# follow-up:
# 1. fleet members -> append original indices to the current fleet
# 2. avoid floats -> compare arrival ratios by cross multiplication
