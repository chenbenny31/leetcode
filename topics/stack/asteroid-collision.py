# problem:
# LC 735 Asteroid Collision (Medium)
# signed asteroids on a line (sign = direction); in a collision the smaller explodes,
# equal sizes both do; return the survivors

# clarify:
# which pairs collide -> only a right-mover followed by a left-mover
# equal sizes -> both explode
# zero value -> assumed not to happen
# all destroyed -> return []

# design:
# stack of survivors
# a left-mover fights the right-movers on top of the survivor stack


# T: O(n), S: O(n)
def asteroid_collision(asteroids):
    stack = []
    for x in asteroids:
        while stack and stack[-1] > 0 and x < 0:
            if stack[-1] < -x:
                stack.pop()
                continue
            if stack[-1] == -x:
                stack.pop()
            break
        else:
            stack.append(x)
    return stack


def test(label, asteroids, want):
    got = asteroid_collision(asteroids)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cascade", [1, 2, -3], [-3])
    test("equal-both-explode", [4, -4], [])
    test("diverging", [-2, -1, 1, 2], [-2, -1, 1, 2])
    test("bigger-right-survives", [3, -1, -2], [3])


main()


# follow-up:
# 1. count destroyed -> subtract survivors from input size
# 2. variable speeds -> process adjacent collision times in a heap
