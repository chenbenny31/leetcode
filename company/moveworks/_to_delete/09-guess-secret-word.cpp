// 09 · Guess the Secret Word (Moveworks report 2025-12, LC 843 shape, Medium) — filter
// words: unique lowercase words of one length; one of them is the secret.
// master.guess(w) returns how many positions of w match the secret.
// Find the secret with few calls to guess
//
// clarify:
// statement known from a short preview -> this is the LC 843 shape; confirm it
// feedback -> exact position matches only (not "right letter, wrong place")
// a guess must come from the list, and the secret is in the list -> yes
// guess limit -> ask; this simple strategy is the Medium version, the minimax guess
//   (follow-up 1) is what makes LC 843 Hard

#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;

// num of positions where a and b hold the same char. T: O(L), S: O(1)
int matches(const string& a, const string& b) {
    int count = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        if (a[i] == b[i]) { count++; }
    }
    return count;
}

// stands in for the interviewer's API; counts the calls for the tests
struct Master {
    string secret;
    int calls = 0;

    int guess(const string& word) {
        calls++;
        return matches(word, secret);
    }
};

// core idea: guess a candidate; keep only the candidates whose match count with the
// guess equals the feedback. The secret always survives, the guess itself never does
// T: O(G * W * L) — G guesses, W words, L word len; S: O(W)
string findSecretWord(const vector<string>& words, Master& master) {
    vector<string> candidates = words;
    while (!candidates.empty()) {
        string guess = candidates[0];
        int got = master.guess(guess);
        if (got == (int)guess.size()) { return guess; }
        vector<string> kept;
        for (const string& w : candidates) {
            if (matches(w, guess) == got) { kept.push_back(w); }
        }
        candidates = kept;
    }
    return "";
}

void test(const string& label, const vector<string>& words, const string& secret,
          int maxCalls) {
    Master master{secret};
    bool ok = findSecretWord(words, master) == secret && master.calls <= maxCalls;
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("single-word", {"cat"}, "cat", 1);
    test("first-guess-hits", {"ab", "cd"}, "ab", 1);
    test("zero-match-filters", {"ab", "cd"}, "cd", 2);
    test("partial-match-filters", {"ab", "ac", "dd"}, "ac", 2);
    test("filter-twice", {"apple", "angle", "ample", "maple", "amble"}, "amble", 3);
}

// follow-up:
// 1. fewer guesses (LC 843 limit) -> minimax: for each candidate, group the others by
//    match count with it; guess the one whose largest group is smallest. O(W^2 * L)
// 2. adversarial word order -> guess a random candidate instead of the first
// 3. Wordle feedback (right letter, wrong place) -> only matches() changes
// 4. Hangman (must/01) -> same idea: keep the words that fit everything known so far
