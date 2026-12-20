# 21 · Walk on a Ring (ByteDance AI Infra, xhs [4]) — DP
# Points 0..m-1 sit on a ring (m = 10 in the report). Each step moves to a neighbor,
# one to the left or one to the right. Starting at 0, how many different walks of
# exactly n steps end back at 0?
#
# clarify:
# n = 0 -> 1 (the empty walk)
# walks -> sequences of moves; going around the ring counts
# big n -> Python ints don't overflow; ask if they want the answer mod 1e9 + 7
# core idea: ways[p] = walks so far that end at p; each step pulls from both neighbors.


# T: O(n * m), S: O(m)
def ring_walks(n, m=10):
    # ways[p] = walks of the current length that end at point p
    ways = [0] * m
    ways[0] = 1
    for _ in range(n):
        nxt = [0] * m
        for p in range(m):
            nxt[p] = ways[(p - 1) % m] + ways[(p + 1) % m]
        ways = nxt
    return ways[0]


def test(label, n, want, m=10):
    print(label, "PASS" if ring_walks(n, m) == want else "FAIL")


def main():
    test("zero-steps", 0, 1)
    test("odd-steps", 1, 0)
    test("there-and-back", 2, 2)
    # C(10, 5) walks that come back, plus 2 that go all the way around
    test("wraps-around", 10, 254)
    test("ring-of-three", 3, 2, 3)


main()

# follow-up:
# 1. n up to 1e18 -> m x m transition matrix, fast power: O(m^3 log n)
# 2. end at point t -> return ways[t]; any start -> ways[s] = 1 instead of ways[0]
# 3. also allow staying put -> nxt[p] adds ways[p]
# 4. answer mod 1e9 + 7 -> take % MOD after each sum
