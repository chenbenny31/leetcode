# Pair Up Players Without Rematches (interview report) — backtracking perfect matching
# players 0..n-1 (n even); played = pairs that already met
# return n / 2 pairs covering all players with no rematch, or [] if impossible
#
# clarify:
# n even and small (<= ~16) -> backtracking ok; odd n -> []
# played unordered, may repeat -> symmetric bool matrix
# any valid answer -> stop at first success
# output pair order -> any


# met[a][b] = a and b already played each other
def build_met(n, played):
    met = [[False] * n for _ in range(n)]
    for a, b in played:
        met[a][b] = True
        met[b][a] = True
    return met


# core idea: the lowest unpaired player tries each later non-rematch partner; undo on fail
# T: O((n - 1)!!), S: O(n^2) — (n - 1) * (n - 3) * ... * 1 pairings; S = met matrix
def pair_up(n, played):
    pairs = []
    if n % 2 != 0:
        return pairs
    met = build_met(n, played)
    # paired[p] = p is in pairs
    paired = [False] * n

    # True if the rest pairs up
    def dfs():
        # lowest unpaired player must get a partner, so only the partner is a choice
        first = 0
        while first < n and paired[first]:
            first += 1
        if first == n:
            return True
        paired[first] = True
        for partner in range(first + 1, n):
            if paired[partner] or met[first][partner]:
                continue
            paired[partner] = True
            pairs.append((first, partner))
            if dfs():
                return True
            pairs.pop()
            paired[partner] = False
        paired[first] = False
        return False

    dfs()
    return pairs


# ==================== follow-up 2 ====================
# cnt all valid pairings -> same dfs, sum the cnts over partners, no early return


# T: O((n - 1)!!), S: O(n^2)
def count_pairings(n, played):
    if n % 2 != 0:
        return 0
    met = build_met(n, played)
    paired = [False] * n

    def dfs():
        first = 0
        while first < n and paired[first]:
            first += 1
        if first == n:
            return 1
        paired[first] = True
        total = 0
        for partner in range(first + 1, n):
            if paired[partner] or met[first][partner]:
                continue
            paired[partner] = True
            total += dfs()
            paired[partner] = False
        paired[first] = False
        return total

    return dfs()


# ==================== follow-up 3 ====================
# max-weight pairing, n <= ~20 -> bitmask DP: pair the lowest unset bit


# weight[a][b] symmetric, n even. T: O(2^n * n), S: O(2^n)
def max_weight_pairing(weight):
    n = len(weight)
    full = 1 << n
    # dp[mask] = best weight with the players of mask paired; -inf = not reachable
    dp = [float("-inf")] * full
    dp[0] = 0
    for mask in range(full - 1):
        if dp[mask] == float("-inf"):
            continue
        first = 0
        while mask & (1 << first):
            first += 1
        for partner in range(first + 1, n):
            if mask & (1 << partner):
                continue
            nxt = mask | (1 << first) | (1 << partner)
            dp[nxt] = max(dp[nxt], dp[mask] + weight[first][partner])
    return dp[full - 1]


# ==================== tests ====================


def is_valid_pairing(n, played, pairs):
    if len(pairs) != n // 2:
        return False
    seen = [False] * n
    for a, b in pairs:
        if a == b or seen[a] or seen[b]:
            return False
        seen[a] = True
        seen[b] = True
        for c, d in played:
            if (a == c and b == d) or (a == d and b == c):
                return False
    return True


def test(label, n, played, possible):
    pairs = pair_up(n, played)
    if possible:
        ok = is_valid_pairing(n, played, pairs)
    else:
        ok = pairs == []
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-history", 4, [], True)
    test("first-choice-strands-last-two", 4, [(2, 3)], True)
    test("only-pair-is-rematch", 2, [(0, 1)], False)
    test("played-everyone", 4, [(0, 1), (0, 2), (3, 0)], False)


main()

# follow-up:
# 1. why not greedy / union-find -> a pair can strand the last two; matching needs undo
# 2. cnt all valid pairings -> same dfs, sum the cnts over partners, no early return
# 3. max-weight pairing, n <= ~20 -> bitmask DP: pair the lowest unset bit
# 4. large n -> max matching in a general graph (Edmonds' blossom); name it only
# 5. 1 flower per house, <= 1 per row / col -> dfs house by house, 4 choices
# 6. mahjong winning hand -> pick the pair, peel triple / run from the smallest tile
