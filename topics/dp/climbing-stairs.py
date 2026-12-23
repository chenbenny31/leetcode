# problem:
# LC 70 Climbing Stairs (Easy)
# how many distinct ways reach the top of n steps, climbing 1 or 2 at a time?

# clarify:
# n = 1 -> 1
# n = 0 -> 1 (outside the LC range)
# order of steps matters -> 1+2 and 2+1 are different ways

# design:
# Fibonacci DP
# ways(i) = ways(i-1) + ways(i-2), keeping only two values


# T: O(n), S: O(1)
def climb_stairs(n):
    prev = 1
    cur = 1
    for i in range(2, n + 1):
        prev, cur = cur, prev + cur
    return cur


def test(label, n, want):
    got = climb_stairs(n)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", 1, 1)
    test("four", 4, 5)
    test("ten", 10, 89)


main()


# follow-up:
# 1. arbitrary steps -> sum dp[i - step] for allowed steps
# 2. large n -> matrix exponentiation modulo M
