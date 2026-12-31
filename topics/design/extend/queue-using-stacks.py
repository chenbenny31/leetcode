# problem:
# LC 232 Implement Queue using Stacks (Easy)
# FIFO queue with push, pop, peek, empty, built from two stacks only

# clarify:
# pop / peek on empty -> not expected (LC), undefined here
# stack ops only -> each vector is used at its back
# empty -> true only if both stacks are empty

# design:
# two stacks, lazy transfer
# push to in; out empty -> pour in into out


# each val moves at most once, so amortized O(1)
# T: O(1) amortized per operation, S: O(n)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    q = MyQueue()
    q.push(1)
    q.push(2)
    test("fifo", q.peek() == 1 and q.pop() == 1, True)
    test("empty", q.pop() == 2 and q.empty(), True)


main()


# follow-up:
# 1. constant worst-case peek -> track the first incoming element
# 2. related problem -> stack/must/min-stack.py
