# problem:
# LC 1381 Design a Stack With Increment Operation
# Push, pop and increment the bottom k values in a bounded stack

# clarify:
# overflow -> ignore push

# design:
# lazy add[k - 1] += val; on pop pass to add[top - 1]


# T: O(1), S: O(capacity)
class CustomStack:
    def __init__(self, cap):
        self.cap = cap
        self.stk = []
        # add[i] = pending increment for stk[0..i]
        self.add = []

    def push(self, val):
        if len(self.stk) < self.cap:
            self.stk.append(val)
            self.add.append(0)

    def pop(self):
        if not self.stk:
            return -1
        inc = self.add.pop()
        val = self.stk.pop() + inc
        if self.add:
            self.add[-1] += inc
        return val

    def increment(self, k, val):
        top = min(k, len(self.stk)) - 1
        if top >= 0:
            self.add[top] += val


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    s = CustomStack(2)
    s.push(2)
    s.push(4)
    s.increment(1, 5)
    test("top", s.pop(), 4)
    test("incremented", s.pop(), 7)
    test("empty", s.pop(), -1)


main()


# follow-up:
# 1. range increments -> store two boundary deltas
# 2. related problem -> stack/must/min-stack.py
