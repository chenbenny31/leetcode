# 23 · Min Stack (extends must/01 valid parentheses, Medium) — LC 155
# a stack with push, pop, top and get_min (smallest stored value), each O(1)
#
# clarify:
# pop / top / get_min on an empty stack -> never called (given)
# the min appears twice -> each entry keeps its own min, so a pop stays correct


# core idea: store with each value the min of everything at or below it; the top pair
# holds the cur min
# T: O(1) per op, S: O(n)
class MinStack:
    def __init__(self):
        # (value, min from the bottom up to this entry)
        self.entries = []

    def push(self, value):
        min_so_far = value
        if self.entries:
            min_so_far = min(value, self.entries[-1][1])
        self.entries.append((value, min_so_far))

    def pop(self):
        self.entries.pop()

    def top(self):
        return self.entries[-1][0]

    def get_min(self):
        return self.entries[-1][1]


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    stack = MinStack()
    stack.push(5)
    check("one", stack.top() == 5 and stack.get_min() == 5)
    stack.push(3)
    stack.push(7)
    check("min-below-top", stack.top() == 7 and stack.get_min() == 3)
    stack.push(3)
    stack.pop()
    check("dup-min-survives-pop", stack.get_min() == 3)
    stack.pop()
    stack.pop()
    check("min-restored-after-pop", stack.top() == 5 and stack.get_min() == 5)


main()

# follow-up:
# 1. two stacks -> a second stack of mins; push when value <= cur min, pop when equal
# 2. O(1) extra space -> store 2 * x - min when x is a new min; prev = 2 * min - stored
# 3. min queue -> monotonic deque: pop larger from the back on push
# 4. queue with two stacks (LC 232) -> push to in; out empty -> pour in into out
