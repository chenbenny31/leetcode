# problem:
# LC 473 Matchsticks to Square
# Can all sticks form four equal sides without breaking sticks

# clarify:
# lengths -> positive

# design:
# place long sticks first and skip equal side loads


# T: O(4^n), S: O(n)
def makesquare(sticks):
    if len(sticks) < 4 or sum(sticks) % 4:
        return False
    target = sum(sticks) // 4
    sticks.sort(reverse=True)
    sides = [0] * 4

    def dfs(i):
        if i == len(sticks):
            return True
        seen = set()
        for j in range(4):
            if sides[j] in seen or sides[j] + sticks[i] > target:
                continue
            seen.add(sides[j])
            sides[j] += sticks[i]
            if dfs(i + 1):
                return True
            sides[j] -= sticks[i]
        return False
    return dfs(0)


def test(label, sticks, want):
    ok = makesquare(sticks) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("possible", [1, 1, 2, 2, 2], True)
    test("too-long", [1, 1, 1, 5], False)
    test("too-few", [1, 1, 1], False)
    test("impossible", [3, 3, 3, 3, 4], False)


main()


# follow-up:
# 1. k buckets -> generalize the number of sides
# 2. related problem -> backtracking/must/partition-k-equal-subsets.py
