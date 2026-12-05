# 17 · First Non-Repeating Char in a Stream (extends must/01, Easy) — count + queue
# chars arrive one at a time; after each one, return the first char that has arrived
# exactly once so far
#
# clarify:
# no such char -> return "#" (ask what the interviewer wants)
# "first" -> earliest arrival among the chars with count 1
# chars -> any

from collections import deque


# core idea: push a char on its first arrival only; pop the front while it is no longer
# unique. Each char is pushed and popped at most once
# T: amortized O(1) per char, S: O(alphabet)
class FirstUnique:
    def __init__(self):
        # count[c] = num of times c has arrived
        self.count = {}
        # chars in arrival order, each pushed once; the front may be stale (count > 1)
        self.candidates = deque()

    def add(self, c):
        if c not in self.count:
            self.count[c] = 0
            self.candidates.append(c)
        self.count[c] += 1

        while self.candidates and self.count[self.candidates[0]] > 1:
            self.candidates.popleft()
        if not self.candidates:
            return "#"
        return self.candidates[0]


def test(label, stream, want):
    first = FirstUnique()
    got = []
    for c in stream:
        got.append(first.add(c))
    print(label, "PASS" if "".join(got) == want else "FAIL")


def main():
    test("single", "z", "z")
    test("first-stays", "ab", "aa")
    test("repeat-none-left", "aa", "a#")
    test("repeat-then-new", "aabcb", "a#bbc")
    test("stale-front-skipped", "abab", "aab#")
    test("third-copy", "aaab", "a##b")


main()

# follow-up:
# 1. whole str given (LC 387) -> one count pass, then the first idx with count 1
# 2. ints, not chars (LC 1429) -> the same dict + deque
# 3. in C, no heap allocation -> int count[256] + a 256-slot ring buffer (extend/16)
# 4. chars come from an interrupt -> the handler only writes a ring buffer; read later
