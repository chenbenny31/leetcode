def fit(word, board, guessed):
    if len(word) != board:
        return False
    for i in range(len(board)):
        if board[i] != '_' and word[i] != board[i]:
            return False
        if board[i] == '_' and word[i] in guessed:
            return False
    return True

def next_letter(words, board, guesses):
    guessed = set(guesses)
    cands = [w for w in words if fit(word, board, gussed)]
    best = ""
    best_hits 0
    best_total = 0
    for i in range(26):
        c = chr(org("a") + i)
        if c in guessed:
            continue
        hits = 0
        total = 0
        for w in cand:
            cnt = w.count(c)
            if cnt > 0:
                hits += 1
                total += cnt
        if (hits, total) > (best_hits, best_total):
            best = c
            best_hits = hits
            best_total = total
    return best
