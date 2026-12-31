# problem:
# LC 1871 Jump Game VII
# Reach the final zero using jumps of length lo to hi onto zeros

# clarify:
# start -> index zero is open

# design:
# maintain a count of reachable indices in the predecessor window


# T: O(n), S: O(n)
def can_reach(s, lo, hi):
    reach = [False] * len(s)
    reach[0] = True
    count = 0
    for i in range(1, len(s)):
        if i >= lo and reach[i - lo]:
            count += 1
        if i > hi and reach[i - hi - 1]:
            count -= 1
        reach[i] = count > 0 and s[i] == "0"
    return reach[-1]


def test(label, s, lo, hi, want):
    ok = can_reach(s, lo, hi) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("reachable", '011010', 2, 3, True)
    test("blocked", '0111', 1, 2, False)


main()


# follow-up:
# 1. path -> keep reachable predecessors in a deque
# 2. related problem -> intervals-greedy/must/jump-game.py
