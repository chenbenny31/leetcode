# LC 846 Hand of Straights (Medium) — greedy from the smallest card with a count map
# return if hand splits into groups of exactly group_size cards with consecutive values
#
# clarify:
# every card must be used -> len % group_size != 0 = False
# dup cards -> ok, they go to different groups
# exactly group_size, not at least -> else LC 659
# group_size >= 1 -> no divide by 0
# value range large -> count map, not an array

from collections import deque


# core idea: the smallest remaining card must start a group; take it + the next
# group_size - 1
# T: O(n log n), S: O(n); C++ uses std::map, begin() = smallest card left
def is_n_straight_hand(hand, group_size):
    if len(hand) % group_size != 0:
        return False
    # counts[card] = copies not grouped yet
    counts = {}
    for card in hand:
        counts[card] = counts.get(card, 0) + 1
    for start in sorted(counts):
        # every copy of start begins its own group
        while counts[start] > 0:
            for card in range(start, start + group_size):
                if counts.get(card, 0) == 0:
                    return False
                counts[card] -= 1
    return True


# ==================== follow-up 2 ====================
# consecutive subsequences of len >= 3 (LC 659) -> extend a run ending at val - 1 first


# nums sorted. T: O(n), S: O(n)
def is_possible(nums):
    # left[val] = copies not used yet
    left = {}
    for val in nums:
        left[val] = left.get(val, 0) + 1
    # ends[val] = runs that end at val
    ends = {}
    for val in nums:
        if left[val] == 0:
            continue
        left[val] -= 1
        if ends.get(val - 1, 0) > 0:
            ends[val - 1] -= 1
            ends[val] = ends.get(val, 0) + 1
        elif left.get(val + 1, 0) > 0 and left.get(val + 2, 0) > 0:
            left[val + 1] -= 1
            left[val + 2] -= 1
            ends[val + 2] = ends.get(val + 2, 0) + 1
        else:
            return False
    return True


# ==================== follow-up 3 ====================
# mahjong winning hand -> try each pair; peel triples / runs from the smallest tile


# one suit, int tiles, 3m + 2 of them. T: O(d * d log d) for d distinct, S: O(d)
def is_winning_hand(tiles):
    counts = {}
    for tile in tiles:
        counts[tile] = counts.get(tile, 0) + 1
    for pair in counts:
        if counts[pair] < 2:
            continue
        rest = counts.copy()
        rest[pair] -= 2
        ok = True
        for tile in sorted(rest):
            # triples first; what is left must start runs
            need = rest[tile] % 3
            if need == 0:
                continue
            if rest.get(tile + 1, 0) < need or rest.get(tile + 2, 0) < need:
                ok = False
                break
            rest[tile + 1] -= need
            rest[tile + 2] -= need
        if ok:
            return True
    return False


# ==================== follow-up 4 ====================
# merge triplets to form target (LC 1899) -> drop triplets above target, max the rest


# T: O(n), S: O(1)
def merge_triplets(triplets, target):
    best = [0, 0, 0]
    for a, b, c in triplets:
        if a > target[0] or b > target[1] or c > target[2]:
            continue
        best[0] = max(best[0], a)
        best[1] = max(best[1], b)
        best[2] = max(best[2], c)
    return best == target


# ==================== follow-up 5 ====================
# O(n) after sorting -> queue of the runs opened at the last group_size values


# cards = sorted [value, count] pairs. T: O(d) for d distinct values, S: O(group_size)
def is_n_straight_sorted(cards, group_size):
    # num of runs opened at each of the last values, oldest first
    q = deque()
    open_runs = 0
    last = None
    for val, cnt in cards:
        # open runs need the value right after the last one
        if open_runs > 0 and val != last + 1:
            return False
        if cnt < open_runs:
            return False
        q.append(cnt - open_runs)
        open_runs = cnt
        last = val
        if len(q) == group_size:
            open_runs -= q.popleft()
    return open_runs == 0


# ==================== tests ====================


def test(label, hand, group_size, want):
    ok = is_n_straight_hand(hand, group_size) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlapping-runs", [3, 2, 4, 1, 2, 3], 3, True)
    test("gap", [1, 2, 4], 3, False)
    test("duplicate-start", [1, 1, 2, 3], 2, False)
    test("size-not-divisible", [1, 2, 3, 4], 3, False)


main()

# follow-up:
# 1. sets of k consecutive nums (LC 1296) -> same problem
# 2. consecutive subsequences of len >= 3 (LC 659) -> extend a run ending at val - 1 first
# 3. mahjong winning hand -> try each pair; peel triples / runs from the smallest tile
# 4. merge triplets to form target (LC 1899) -> drop triplets above target, max the rest
# 5. O(n) after sorting -> queue of the runs opened at the last group_size values
