# 09 · Guess the Secret Word (Moveworks report 2025-12, LC 843 shape) — filter
# words: unique lowercase words of one length; one of them is the secret
# master.guess(w) returns how many positions of w match the secret
# find the secret with few calls to guess
#
# clarify:
# statement known from a short preview -> this is the LC 843 shape; confirm it
# feedback -> exact position matches only (not "right letter, wrong place")
# a guess must come from the list -> yes
# the secret is in the list -> yes
# guess limit -> ask; the simple strategy below is the Medium version, the minimax
#   guess (follow-up 1) is what makes LC 843 Hard


# T: O(L), S: O(1)
def matches(a, b):
    count = 0
    for i in range(len(a)):
        if a[i] == b[i]:
            count += 1
    return count


# core idea: guess a candidate; keep the candidates with the same match count as it
# the secret always survives the filter; the guess itself never does
# T: O(G * W * L) — G guesses, W words, L word len; S: O(W)
def find_secret_word(words, master):
    cands = list(words)
    while cands:
        guess = cands[0]
        got = master.guess(guess)
        if got == len(guess):
            return guess
        kept = []
        for w in cands:
            if matches(w, guess) == got:
                kept.append(w)
        cands = kept
    return ""


class Master:
    def __init__(self, secret):
        self.secret = secret
        self.calls = 0

    def guess(self, word):
        self.calls += 1
        return matches(word, self.secret)


def test(label, words, secret, max_calls):
    master = Master(secret)
    ok = find_secret_word(words, master) == secret and master.calls <= max_calls
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single-word", ["cat"], "cat", 1)
    test("first-guess-hits", ["ab", "cd"], "ab", 1)
    test("zero-match-filters", ["ab", "cd"], "cd", 2)
    test("partial-match-filters", ["ab", "ac", "dd"], "ac", 2)
    test("filter-twice", ["apple", "angle", "ample", "maple", "amble"], "amble", 3)


main()

# follow-up:
# 1. fewer guesses (LC 843 limit) -> minimax: for each candidate, group the others by
#    match count with it; guess the one whose largest group is smallest. O(W^2 * L)
# 2. adversarial word order -> guess a random candidate instead of the first
# 3. Wordle feedback (right letter, wrong place) -> only matches() changes; the
#    filter loop stays
# 4. Hangman (must/01) -> same idea: keep the words that fit everything known so far
