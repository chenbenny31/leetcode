# LC 895 Maximum Frequency Stack (Hard) — frequency -> stack of values
# push(val); pop() removes and returns the most frequent value; among equally frequent
# values, the one pushed most recently
#
# clarify:
# pop on an empty stack -> not given
# a frequency counts only the copies still in the stack
# tie -> the value pushed most recently

from collections import defaultdict, deque


# core idea: one stack per frequency level; a value with cnt c sits in stacks 1..c, so
# the top of the highest stack is always the answer
# T: O(1) per op, S: O(pushes)
class FreqStack:
    def __init__(self):
        # freq[val] = cur num of copies of val
        self.freq = defaultdict(int)
        # group[c] = values that reached cnt c, in push order (top = most recent)
        self.group = defaultdict(list)
        # highest cnt present
        self.max_freq = 0

    def push(self, val):
        self.freq[val] += 1
        cnt = self.freq[val]
        if cnt > self.max_freq:
            self.max_freq = cnt
        self.group[cnt].append(val)

    def pop(self):
        val = self.group[self.max_freq].pop()
        self.freq[val] -= 1
        # the level is empty: the next highest cnt is exactly one less
        if not self.group[self.max_freq]:
            self.max_freq -= 1
        return val


# ==================== follow-up 2 ====================
# peek() -> group[max_freq][-1] without popping

class PeekFreqStack(FreqStack):
    def peek(self):
        return self.group[self.max_freq][-1]


# ==================== follow-up 3 ====================
# ties -> the oldest first: each level is a queue, pop from its front

class FreqQueueStack:
    def __init__(self):
        self.freq = defaultdict(int)
        # group[c] = values in the order they reached cnt c
        self.group = defaultdict(deque)
        self.max_freq = 0

    def push(self, val):
        self.freq[val] += 1
        cnt = self.freq[val]
        self.max_freq = max(self.max_freq, cnt)
        self.group[cnt].append(val)

    def pop(self):
        val = self.group[self.max_freq].popleft()
        self.freq[val] -= 1
        if not self.group[self.max_freq]:
            self.max_freq -= 1
        return val


# ==================== tests ====================


def test(label, pushes, want):
    stack = FreqStack()
    for val in pushes:
        stack.push(val)
    got = []
    for _ in range(len(want)):
        got.append(stack.pop())
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("most-frequent", [1, 2, 1], [1, 2, 1])
    test("tie-most-recent", [1, 2, 2, 1], [1, 2, 2, 1])
    test("plain-stack", [3, 4, 5], [5, 4, 3])


main()

# follow-up:
# 1. why not a heap of (freq, push time, val) -> works, but O(log n) per op
# 2. peek() -> group[max_freq][-1] without popping
# 3. ties -> the oldest first: each level is a queue, pop from its front
