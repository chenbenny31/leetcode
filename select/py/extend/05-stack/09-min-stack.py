# LC 155 Min Stack (Medium) — stack of (val, min so far) pairs
# stack with push, pop, top, getMin (smallest stored), each O(1)
#
# clarify:
# pop / top / getMin on empty -> assume never called
# dup of the min -> each entry keeps its own min, pop stays correct
# val range -> matters only for the O(1) extra space trick (follow-up 2)

import heapq
from collections import deque


# core idea: store with each val the min of everything at or below it; top pair = cur min
# T: O(1) per op, S: O(n)
class MinStack:
    def __init__(self):
        # (val, min from bottom up to this entry)
        self.entries = []

    def push(self, val):
        min_so_far = val
        if self.entries:
            min_so_far = min(val, self.entries[-1][1])
        self.entries.append((val, min_so_far))

    def pop(self):
        self.entries.pop()

    def top(self):
        return self.entries[-1][0]

    def getMin(self):
        return self.entries[-1][1]


# ==================== follow-up 1 ====================
# max stack with popMax (LC 716) -> stack + max-heap, lazy delete by push id

# C++ can use list + map of iterators instead. T: O(log n) amortized, S: O(n)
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


# ==================== follow-up 2 ====================
# O(1) extra space -> store 2 * val - min for a new min; prev min = 2 * min - stored

# a stored val below cur_min marks a new min; C++ needs long long for 2 * val
class MinStackConstantExtra:
    def __init__(self):
        self.stk = []
        self.cur_min = 0

    def push(self, val):
        if not self.stk:
            self.stk.append(val)
            self.cur_min = val
        elif val < self.cur_min:
            self.stk.append(2 * val - self.cur_min)
            self.cur_min = val
        else:
            self.stk.append(val)

    def pop(self):
        stored = self.stk.pop()
        if stored < self.cur_min:
            self.cur_min = 2 * self.cur_min - stored

    def top(self):
        stored = self.stk[-1]
        if stored < self.cur_min:
            return self.cur_min
        return stored

    def getMin(self):
        return self.cur_min


# ==================== follow-up 3 ====================
# min queue -> monotonic deque: pop larger from back on push, pop front when it leaves

# T: O(1) amortized, S: O(n)
class MinQueue:
    def __init__(self):
        self.q = deque()
        # non-decreasing; front = min of q
        self.mins = deque()

    def push(self, val):
        self.q.append(val)
        # equal vals stay, one per copy in q
        while self.mins and self.mins[-1] > val:
            self.mins.pop()
        self.mins.append(val)

    def pop(self):
        val = self.q.popleft()
        if val == self.mins[0]:
            self.mins.popleft()
        return val

    def get_min(self):
        return self.mins[0]


# ==================== follow-up 4 ====================
# increment bottom k (LC 1381) -> lazy add[k - 1] += val; on pop pass to add[top - 1]

# all ops O(1), S: O(cap)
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


# ==================== follow-up 5 ====================
# queue with two stacks (LC 232) -> push to in; out empty -> pour in into out

# each val moves at most once, so amortized O(1)
class MyQueue:
    def __init__(self):
        self.in_stk = []
        # reversed order: the oldest val on top
        self.out_stk = []

    def push(self, val):
        self.in_stk.append(val)

    def pour(self):
        if not self.out_stk:
            while self.in_stk:
                self.out_stk.append(self.in_stk.pop())

    def pop(self):
        self.pour()
        return self.out_stk.pop()

    def peek(self):
        self.pour()
        return self.out_stk[-1]

    def empty(self):
        return not self.in_stk and not self.out_stk


# ==================== tests ====================


def main():
    stack = MinStack()
    stack.push(5)
    stack.push(3)
    stack.push(7)
    print("min-below-top-7-3", stack.top(), stack.getMin())
    stack.push(3)
    stack.pop()
    print("duplicate-min-survives-pop-3", stack.getMin())
    stack.pop()
    stack.pop()
    print("min-restored-after-pop-5-5", stack.top(), stack.getMin())


main()

# follow-up:
# 1. max stack with popMax (LC 716) -> stack + max-heap, lazy delete by push id
# 2. O(1) extra space -> store 2 * val - min for a new min; prev min = 2 * min - stored
# 3. min queue -> monotonic deque: pop larger from back on push, pop front when it leaves
# 4. increment bottom k (LC 1381) -> lazy add[k - 1] += val; on pop pass to add[top - 1]
# 5. queue with two stacks (LC 232) -> push to in; out empty -> pour in into out
# 6. frequency stack (LC 895) -> dict val -> cnt + one stack per cnt; pop from max cnt
