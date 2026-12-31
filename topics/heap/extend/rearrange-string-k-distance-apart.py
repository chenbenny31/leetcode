# problem:
# LC 358 Rearrange String K Distance Apart
# Reorder a string so equal characters are at least k positions apart

# clarify:
# impossible -> empty string

# design:
# heap + a cooldown queue of k


import heapq


from collections import deque


# T: O(n*log(26)), S: O(n)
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


def test(label, s, k, want):
    ok = rearrange_k_apart(s, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("impossible", 'aaa', 2, '')
    test("valid", 'aba', 2, 'aba')


main()


# follow-up:
# 1. allow idle slots -> advance time when no letter is ready
# 2. related problem -> heap/must/reorganize-string.py
