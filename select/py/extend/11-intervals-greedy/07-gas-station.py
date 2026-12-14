# LC 134 Gas Station (Medium) — one-pass greedy, reset start on negative tank
# circular route: gas[i] at station i, cost[i] to drive to the next one. Return the start
# station that completes the loop (unique if it exists), else -1.
#
# clarify:
# tank -> starts empty, no size limit
# direction -> one way, i -> i + 1
# several answers -> the statement says unique
# tank may hit exactly 0 -> ok, still moves on


# core idea: if the tank goes negative at i, no start in [start, i] works, so restart at
# i + 1; a start exists iff the total net gas >= 0
# T: O(n), S: O(1)
def can_complete_circuit(gas, cost):
    # net gas over the whole loop
    total = 0
    # net gas since the cur start
    tank = 0
    start = 0
    for i in range(len(gas)):
        total += gas[i] - cost[i]
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    if total < 0:
        return -1
    return start


# ==================== follow-up 2 ====================
# all valid starts (not unique) -> prefix sums + min after start and min before it


# start i works iff no prefix of the loop from i drops below 0. T: O(n), S: O(n)
def all_starts(gas, cost):
    n = len(gas)
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] + gas[i] - cost[i]
    # after[i] = min of pre[i + 1..n]
    after = [float("inf")] * (n + 1)
    for i in range(n - 1, -1, -1):
        after[i] = min(after[i + 1], pre[i + 1])
    result = []
    # min of pre[1..i], the wrapped part
    before = float("inf")
    for i in range(n):
        lowest = min(after[i] - pre[i], pre[n] - pre[i] + before)
        if lowest >= 0:
            result.append(i)
        before = min(before, pre[i + 1])
    return result


# ==================== tests ====================


def test(label, gas, cost, want):
    ok = can_complete_circuit(gas, cost) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("start-last", [1, 1, 5], [2, 2, 1], 2)
    test("start-middle", [1, 4, 2], [3, 1, 2], 1)
    test("not-enough", [1, 2], [2, 2], -1)
    test("single", [5], [4], 0)


main()

# follow-up:
# 1. why total >= 0 suffices -> the part before start is < 0, so the rest covers it
# 2. all valid starts (not unique) -> prefix sums + min after start and min before it
# 3. prefix view -> start = the station after the min prefix sum of gas - cost
