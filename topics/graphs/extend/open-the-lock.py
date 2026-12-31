# problem:
# LC 752 Open the Lock
# Minimize wheel turns from 0000 to target while avoiding deadends

# clarify:
# unreachable -> -1

# design:
# BFS over lock states, rotating one wheel by one tick per edge


from collections import deque


# LC 752: 4 wheels, one wheel one step per move, from "0000"; -1 if impossible
# T: O(10000), S: O(10000)
def open_lock(deadends, target):
    seen = set(deadends)
    if "0000" in seen:
        return -1
    seen.add("0000")
    q = deque(["0000"])
    moves = 0
    while q:
        for _ in range(len(q)):
            cur = q.popleft()
            if cur == target:
                return moves
            wheels = list(cur)
            for i in range(4):
                original = wheels[i]
                for delta in [1, -1]:
                    wheels[i] = str((int(original) + delta) % 10)
                    nxt = "".join(wheels)
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
                wheels[i] = original
        moves += 1
    return -1


def test(label, deadends, target, want):
    ok = open_lock(deadends, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wrap", [], '0009', 1)
    test("blocked-start", ['0000'], '0001', -1)
    blocked = ["000" + str(i) for i in (1, 9)]
    blocked += ["0010", "0090", "0100", "0900", "1000", "9000"]
    test("trapped", blocked, "1111", -1)


main()


# follow-up:
# 1. larger state space -> bidirectional BFS
# 2. related problem -> graphs/must/word-ladder.py
