"""
Give a dict, the board and guessed letter, return the next letter to guess:
un-guessed letter found in most dict words, still fit in board
"""

"""
clarify:
    e.g. "a__le", "ae", {"apple", "ample"} -> "l"
    guesses is string: revealed + wrong guessed
    a fit word: same len, match revealed and no guessed at '_'
    count hit words not freq of letter
    tie on words: high freq in fit word
    no fit words -> ""
"""

def fits(word, board, guesses):
    if (len(word) != len(board)):
        return False
    for i in range(len(board)):
        if board[i] != "_" and word[i] != board[i]:
            return False
        if board[i] == "-" and word[i] in guesses:
            return False
    return True

# keep the word fits board, for each un-guesses letter, count num of hit fit-word
# T: O(26WL), S: O(W), W=len(words), L=max(len(word))
def next_letter(words, board, guesses):
    guessed = set(guesses)
    
    cands = [w for w in words if fits(w, board, guessed)]

    best = ""
    best_count = 0
    best_total = 0

    for i in range(26):
        c = chr(ord("a") + i)
        if c in guessed:
            continue
        count = 0
        total = 0
        for word in cands:
            k = word.count(c)
            if (k > 0):
                count += 1
                total += k

        if (count, total) > (best_count, best_total):
            best = c
            best_count = count
            best_total = total

    return best

def test(label, words, board, guesses, want):
    ok = next_letter(words, board, guesses) == want
    print(label, "PASS" if ok else "FAIL")

def main():
    test("most-words", ["apple", "adlle"], "a___e", "ae", "l")
    test("tie-break", ["acc", "abd"], "a__", "a", "c")
    test("no-fit", ["cat", "dog"], "_____", "", "")

main()
