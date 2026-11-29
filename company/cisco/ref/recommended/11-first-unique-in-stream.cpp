// 11 · First Non-Repeating Char in a Stream (Cisco embedded guide list, Easy)
// chars arrive one at a time; after each one, return the first char that has arrived
// exactly once so far
//
// clarify:
// no such char -> return '#' (ask what the interviewer wants)
// chars -> any byte, so the counts are an array of 256, not a hash map
// "first" -> earliest arrival among the chars with count 1

#include <iostream>
#include <string>
#include <queue>

using std::cout;
using std::string;
using std::queue;

class FirstUnique {
    // cnt[c] = times c has arrived
    int cnt[256] = {};
    // chars in arrival order, each pushed once; the front may be stale (count > 1)
    queue<unsigned char> candidates;

public:
    // core idea: push a char on its first arrival only; pop the front while it is no
    // longer unique. Each char is pushed and popped at most once.
    // T: amortized O(1) per char, S: O(256)
    char add(char c) {
        unsigned char u = c;
        cnt[u]++;
        if (cnt[u] == 1) { candidates.push(u); }
        while (!candidates.empty() && cnt[candidates.front()] > 1) { candidates.pop(); }
        if (candidates.empty()) { return '#'; }
        return candidates.front();
    }
};

void test(const string& label, const string& stream, const string& want) {
    FirstUnique first;
    string got;
    for (char c : stream) { got += first.add(c); }
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("repeat-then-new", "aabcb", "a#bbc");
    test("all-repeat", "abab", "aab#");
    test("single", "z", "z");
}

// follow-up:
// 1. whole string given (LC 387) -> one count pass, then the first idx with count 1
// 2. ints, not chars (LC 1429) -> unordered_map for the counts, same queue
// 3. no heap allocation (embedded) -> the queue holds at most 256 entries: a fixed
//    array used as a ring buffer (recommended/10)
// 4. chars come from an interrupt handler -> the handler only writes into a ring
//    buffer; this code runs in the main loop and reads from it
