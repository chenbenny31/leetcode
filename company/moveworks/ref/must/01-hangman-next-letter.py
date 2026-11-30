# 01 · Hangman, Next Letter (Moveworks phone screen, Medium) — filter + count
# given a dictionary, the board ("a__le", '_' = unknown) and every letter guessed so far,
# return the next letter to guess: the unguessed letter found in the most dictionary
# words that still fit the board
#
# clarify:
# statement known only from short reports -> this is the usual version; confirm it
# guessed includes the revealed letters and the wrong guesses -> yes
# a word fits -> same len, revealed spots equal, and no guessed letter at a '_' spot
#   (a guessed letter would have been revealed there)
# count words or occurrences -> words (a letter twice in a word still reveals in 1 guess)
# tie on words -> more total occurrences in the fitting words, then smallest letter
# no word fits -> return ""


# T: O(len), S: O(1)
def fits(word, board, guessed):
    if len(word) != len(board):
        return False
    for i in range(len(board)):
        if board[i] != "_" and word[i] != board[i]:
            return False
        if board[i] == "_" and word[i] in guessed:
            return False
    return True


# core idea: keep the words that fit the board; the unguessed letter in most of them wins
# T: O(26 * W * L), S: O(W) — W = num of words, L = word len
def next_letter(words, board, guesses):
    # letters already guessed, right or wrong
    guessed = set(guesses)

    # words that still fit the board
    cands = [w for w in words if fits(w, board, guessed)]

    best = ""
    # num of fitting words containing best, and its total count in them (tie-break)
    best_hits = 0
    best_total = 0
    for i in range(26):
        c = chr(ord("a") + i)
        if c in guessed:
            continue
        hits = 0
        total = 0
        for w in cands:
            cnt = w.count(c)
            if cnt > 0:
                hits += 1
                total += cnt
        # tuples compare hits first, then total; scanning a..z with strict >,
        # the smaller letter wins a full tie
        if (hits, total) > (best_hits, best_total):
            best = c
            best_hits = hits
            best_total = total
    return best


def test(label, words, board, guesses, want):
    ok = next_letter(words, board, guesses) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("most-words", ["ab", "ac"], "__", "", "a")
    test("tie-smallest-letter", ["ab"], "__", "", "a")
    test("tie-more-occurrences", ["abb"], "___", "", "b")
    test("words-not-occurrences", ["aa", "bc", "bd"], "__", "", "b")
    test("skip-guessed", ["ab"], "a_", "a", "b")
    test("wrong-len", ["ab", "c"], "_", "", "c")
    test("revealed-must-match", ["ab", "cd", "ce"], "a_", "a", "b")
    test("wrong-guess-filters", ["zy", "cd", "ad"], "__", "c", "a")
    test("no-fit", ["ab"], "_", "", "")
    test("all-revealed", ["ab"], "ab", "ab", "")


main()

# follow-up:
# 1. letter for a given '_' -> one more dimension: pos_cnt[i][word[i]] += 1
# 2. board after guessing c -> dict pattern ("_pp__") -> num of fitting words
# 3. min worst-case candidates -> minimax: per letter, pattern -> count; min of max group
# 4. play a whole game -> loop guess / reveal until no '_' or out of misses
# 5. guess the word with match counts (LC 843) -> same minimax, group by match count
# 6. many games, big dict -> bucket words by len once
