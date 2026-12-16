# 23 · Reverse Additive Coordinate Moves (Cloudflare question bank, PracHub, Hard)
# Only the title is public; this file assumes the LC 780 Reaching Points rules:
# from (x, y) one move goes to (x, x + y) or (x + y, y). All values are positive ints
# up to 1e9. Can (sx, sy) reach (tx, ty)?
#
# clarify:
# which moves exactly -> confirm the two moves above before coding
# zero or negative values -> assume none (with 0 the backward step can loop)


# core idea: walk back from the target; the larger coordinate must have been made
# last, so subtract the smaller one, many times at once with %
# T: O(log max(tx, ty)) like Euclid's gcd, S: O(1)
def reaching_points(sx, sy, tx, ty):
    while tx >= sx and ty >= sy:
        if tx == ty:
            break
        if tx > ty:
            if ty > sy:
                tx %= ty
            else:
                # ty is fixed now: tx must come down to sx in steps of ty
                return (tx - sx) % ty == 0
        else:
            if tx > sx:
                ty %= tx
            else:
                return (ty - sy) % tx == 0
    return tx == sx and ty == sy


def test(label, sx, sy, tx, ty, want):
    print(label, "PASS" if reaching_points(sx, sy, tx, ty) == want else "FAIL")


def main():
    test("reachable", 1, 1, 3, 5, True)
    test("equal-target-unreachable", 1, 1, 2, 2, False)
    test("already-there", 1, 1, 1, 1, True)
    test("one-axis-fixed-big", 1, 1, 1, 10 ** 9, True)


main()

# follow-up:
# 1. return the moves -> record each backward subtraction (count = quotient), reverse
