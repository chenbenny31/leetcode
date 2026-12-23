# problem:
# LC 1494 Parallel Courses II (Hard)
# min num of semesters to take all n courses, given prereq pairs {a, b} (a before b)
# and at most k courses per semester

# clarify:
# n -> small (<= 15), so every set of courses can be a state
# courses -> numbered 1..n, stored as bits 0..n-1
# prereq cycle -> none, assumed (given)
# a course and its prereq in one semester -> not allowed

# design:
# bitmask DP
# dp over sets of done courses; take any <= k of the available ones next


# T: O(3^n + n * 2^n), S: O(2^n)
def min_number_of_semesters(n, relations, k):
    need = [0] * n
    for a, b in relations:
        need[b - 1] |= 1 << (a - 1)
    full = (1 << n) - 1
    dp = [n + 1] * (full + 1)
    dp[0] = 0
    for done in range(full):
        if dp[done] > n:
            continue
        ready = 0
        for i in range(n):
            if not done & (1 << i) and need[i] & done == need[i]:
                ready |= 1 << i
        take = ready
        while take:
            if take.bit_count() <= k:
                nxt = done | take
                dp[nxt] = min(dp[nxt], dp[done] + 1)
            take = (take - 1) & ready
    return dp[full] if dp[full] <= n else -1


def test(label, n, relations, k, want):
    got = min_number_of_semesters(n, relations, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("independent", 3, [], 2, 2)
    test("chain-with-fillers", 5, [[1, 2], [2, 3]], 2, 3)
    test("diamond", 4, [[1, 2], [1, 3], [2, 4], [3, 4]], 2, 3)


main()


# follow-up:
# 1. unlimited seats -> count BFS levels
# 2. recover terms -> save chosen subsets on improvement
