# problem:
# LC 716 Max Stack
# Support stack operations plus peekMax and popMax

# clarify:
# maximum tie -> remove the most recent copy

# design:
# stack + max-heap, lazy delete by push id


import heapq


# T: O(log n) amortized, S: O(n) for n pushes
class MaxStack:
    def __init__(self):
        # (val, push id), in push order
        self.stk = []
        # (-val, -push id): largest val first, the latest push among equals
        self.heap = []
        # push ids popped from one structure but still sitting in the other
        self.removed = set()
        self.next_id = 0

    def push(self, val):
        self.stk.append((val, self.next_id))
        heapq.heappush(self.heap, (-val, -self.next_id))
        self.next_id += 1

    # drop dead entries from the top of the stack
    def clean_stack(self):
        while self.stk[-1][1] in self.removed:
            self.stk.pop()

    def clean_heap(self):
        while -self.heap[0][1] in self.removed:
            heapq.heappop(self.heap)

    def pop(self):
        self.clean_stack()
        val, push_id = self.stk.pop()
        self.removed.add(push_id)
        return val

    def top(self):
        self.clean_stack()
        return self.stk[-1][0]

    def peekMax(self):
        self.clean_heap()
        return -self.heap[0][0]

    def popMax(self):
        self.clean_heap()
        neg_val, neg_id = heapq.heappop(self.heap)
        self.removed.add(-neg_id)
        return -neg_val


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    s = MaxStack()
    s.push(5)
    s.push(1)
    s.push(5)
    test("pop-max", s.popMax() == 5 and s.top() == 1, True)
    test("remaining", s.peekMax(), 5)
    test("pop", s.pop(), 1)
    test("next-max", s.peekMax(), 5)
    s.push(8)
    test("pop-new-max", s.pop(), 8)
    test("restored", s.peekMax(), 5)


main()


# follow-up:
# 1. minimum instead -> reverse the heap priority
# 2. related problem -> stack/must/min-stack.py
