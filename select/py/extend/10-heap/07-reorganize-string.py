# LC 767 Reorganize String (Medium) — max-heap greedy by remaining count
# rearrange s (lowercase) so no two adjacent chars are equal; return any such str, or
# "" if impossible
#
# clarify:
# chars -> lowercase a-z only
# several valid answers -> any
# impossible -> ""
# single char -> itself

import heapq
from collections import deque


# core idea: pop the two most frequent letters, write both, push back what is left
# T: O(n log 26), S: O(26) besides the output
def reorganize_string(s):
    # count[letter] = copies of that letter in s
    count = [0] * 26
    for ch in s:
        count[ord(ch) - ord("a")] += 1
    # (-remaining count, letter), most remaining on top
    heap = []
    for i in range(26):
        if count[i] > 0:
            heapq.heappush(heap, (-count[i], chr(ord("a") + i)))

    result = []
    while len(heap) >= 2:
        neg_a, letter_a = heapq.heappop(heap)
        neg_b, letter_b = heapq.heappop(heap)
        # last round's letter_b never outranks its letter_a once both lose one, so this
        # round's letter_a differs from the last char written
        result.append(letter_a)
        result.append(letter_b)
        if neg_a < -1:
            heapq.heappush(heap, (neg_a + 1, letter_a))
        if neg_b < -1:
            heapq.heappush(heap, (neg_b + 1, letter_b))
    if heap:
        # one letter left: only one copy may remain, or it would sit next to itself
        neg, letter = heap[0]
        if neg < -1:
            return ""
        result.append(letter)
    return "".join(result)


# ==================== follow-up 2 ====================
# no heap, O(n) -> most frequent letter into pos 0, 2, 4.., then the rest


# possible iff max count <= (n + 1) // 2. T: O(n + 26), S: O(26) besides the output
def reorganize_string_fill(s):
    n = len(s)
    count = [0] * 26
    for ch in s:
        count[ord(ch) - ord("a")] += 1
    top = 0
    for i in range(26):
        if count[i] > count[top]:
            top = i
    if count[top] > (n + 1) // 2:
        return ""
    result = [""] * n
    pos = 0
    # the top letter goes first, so it only takes even pos
    order = [top]
    for i in range(26):
        if i != top:
            order.append(i)
    for i in order:
        for _ in range(count[i]):
            result[pos] = chr(ord("a") + i)
            pos += 2
            if pos >= n:
                pos = 1
    return "".join(result)


# ==================== follow-up 3 ====================
# same letters at least k apart (LC 358) -> heap + a cooldown queue of k


# T: O(n log 26), S: O(26 + k)
def rearrange_k_apart(s, k):
    count = [0] * 26
    for ch in s:
        count[ord(ch) - ord("a")] += 1
    heap = []
    for i in range(26):
        if count[i] > 0:
            heapq.heappush(heap, (-count[i], chr(ord("a") + i)))
    result = []
    # the letters of the last k - 1 pos, not usable yet (copies left may be 0)
    q = deque()
    while heap:
        neg, letter = heapq.heappop(heap)
        result.append(letter)
        q.append((neg + 1, letter))
        if len(q) >= k:
            item = q.popleft()
            if item[0] < 0:
                heapq.heappush(heap, item)
    # letters stuck in cooldown: no valid arrangement
    if len(result) < len(s):
        return ""
    return "".join(result)


# ==================== tests ====================


# valid = same letters as s and no equal neighbors
def valid(s, got):
    if len(got) != len(s):
        return False
    count = [0] * 26
    for ch in s:
        count[ord(ch) - ord("a")] += 1
    for ch in got:
        count[ord(ch) - ord("a")] -= 1
    for diff in count:
        if diff != 0:
            return False
    for i in range(1, len(got)):
        if got[i] == got[i - 1]:
            return False
    return True


def test(label, s, possible):
    got = reorganize_string(s)
    if possible:
        ok = valid(s, got)
    else:
        ok = got == ""
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-letters", "aab", True)
    test("impossible", "aaab", False)
    test("many-letters", "aaabbc", True)
    test("single", "z", True)


main()

# follow-up:
# 1. why pop two -> the second pick differs from the first, no need to remember the last
# 2. no heap, O(n) -> most frequent letter into pos 0, 2, 4.., then the rest
# 3. same letters at least k apart (LC 358) -> heap + a cooldown queue of k
# 4. only feasibility -> max count <= (n + 1) // 2
