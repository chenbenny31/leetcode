# LC 1429 First Unique Number (Medium) — queue + cnt, lazy cleanup
# FirstUnique(nums) then add(value); showFirstUnique() returns the oldest value that has
# appeared exactly once so far, or -1 (Amazon "oldest one-time visitor" family)
#
# clarify:
# "oldest" -> order of first arrival
# a value seen twice -> never unique again
# no unique value -> -1
# values -> positive ints, so -1 is safe

import heapq
from collections import defaultdict, deque


# core idea: every value enters the queue once, in arrival order; the front is dropped
# lazily once it has been seen again
# T: O(1) amortized per op, S: O(distinct values)
class FirstUnique:
    def __init__(self, nums):
        # values in first-arrival order; the front may be stale (cnt > 1)
        self.q = deque()
        # counts[val] = times val has been added
        self.counts = defaultdict(int)
        for num in nums:
            self.add(num)

    def add(self, value):
        self.counts[value] += 1
        if self.counts[value] == 1:
            self.q.append(value)

    def showFirstUnique(self):
        # each value is popped at most once, so this is O(1) amortized
        while self.q and self.counts[self.q[0]] > 1:
            self.q.popleft()
        if not self.q:
            return -1
        return self.q[0]


# ==================== follow-up 1 ====================
# strict O(1) per op -> linked list of uniques + dict val -> node, unlink on a repeat

class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None


class StrictFirstUnique:
    def __init__(self, nums):
        # sentinels; between them the unique values, oldest first
        self.head = Node(0)
        self.tail = Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        # nodes[val] = its node while unique, None once it repeated
        self.nodes = {}
        for num in nums:
            self.add(num)

    def add(self, value):
        if value not in self.nodes:
            node = Node(value)
            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node
            self.nodes[value] = node
        elif self.nodes[value] is not None:
            node = self.nodes[value]
            node.prev.next = node.next
            node.next.prev = node.prev
            self.nodes[value] = None

    def showFirstUnique(self):
        if self.head.next is self.tail:
            return -1
        return self.head.next.val


# ==================== follow-up 2 ====================
# unique within the last k events -> cnts can fall back to 1: heap of sole positions

# T: O(log k) amortized per op; stale heap entries are dropped when they reach the top
class WindowFirstUnique:
    def __init__(self, k):
        self.k = k
        # num of events so far = the position of the next one
        self.total = 0
        # the last k values, oldest first
        self.window = deque()
        # positions[val] = its event positions inside the window
        self.positions = defaultdict(deque)
        # (position, val), pushed whenever val is down to one copy
        self.heap = []

    def mark(self, val):
        if len(self.positions[val]) == 1:
            heapq.heappush(self.heap, (self.positions[val][0], val))

    def add(self, value):
        self.window.append(value)
        self.positions[value].append(self.total)
        self.total += 1
        self.mark(value)
        if len(self.window) > self.k:
            old = self.window.popleft()
            self.positions[old].popleft()
            self.mark(old)

    def showFirstUnique(self):
        while self.heap:
            pos, val = self.heap[0]
            if len(self.positions[val]) == 1 and self.positions[val][0] == pos:
                return val
            heapq.heappop(self.heap)
        return -1


# ==================== follow-up 3 ====================
# first unique char of a str (LC 387) -> cnt, then the first position with cnt 1

# T: O(n), S: O(26)
def first_uniq_char(s):
    counts = defaultdict(int)
    for ch in s:
        counts[ch] += 1
    for i in range(len(s)):
        if counts[s[i]] == 1:
            return i
    return -1


# ==================== tests ====================


def main():
    first = FirstUnique([2, 3, 5])
    print("oldest-first-2", first.showFirstUnique())
    first.add(2)
    print("repeat-drops-out-3", first.showFirstUnique())
    first.add(3)
    first.add(5)
    print("none-left-minus-1", first.showFirstUnique())
    first.add(7)
    print("new-unique-7", first.showFirstUnique())


main()

# follow-up:
# 1. strict O(1) per op -> linked list of uniques + dict val -> node, unlink on a repeat
# 2. unique within the last k events -> cnts can fall back to 1: heap of sole positions
# 3. first unique char of a str (LC 387) -> cnt, then the first position with cnt 1
