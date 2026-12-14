// LC 32 Longest Valid Parentheses (Hard) — stack of indices
// s has only '(' and ')'; return the len of the longest well-formed substring
//
// clarify:
// empty s -> return 0
// adjacent groups "()()" -> counted as one substring
// output -> the len only, not the substring

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: stack of indices; its bottom is the idx just before the current valid run
// T: O(n), S: O(n)
int longestValidParentheses(const string& s) {
    // bottom = last unmatched ')' (or -1); above it = indices of unmatched '('
    vector<int> stk = {-1};
    int n = s.size(), best = 0;

    for (int i = 0; i < n; i++) {
        if (s[i] == '(') {
            stk.push_back(i);
            continue;
        }

        stk.pop_back();   // match the top '(', or discard the old base
        if (stk.empty()) {
            stk.push_back(i);   // unmatched ')': nothing valid can cross it
        } else {
            best = max(best, i - stk.back());
        }
    }

    return best;
}

// core idea: count '(' and ')' in a left-to-right pass, then a right-to-left pass
// T: O(n), S: O(1)
int longestValidCounter(const string& s) {
    int n = s.size(), best = 0;
    int open = 0, close = 0;

    for (int i = 0; i < n; i++) {
        if (s[i] == '(') { open++; } else { close++; }
        if (open == close) { best = max(best, 2 * close); }
        // an extra ')' can never be matched: restart after it
        if (close > open) { open = close = 0; }
    }

    // the reverse pass catches runs like "(()" where open never comes down to close
    open = close = 0;

    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == '(') { open++; } else { close++; }
        if (open == close) { best = max(best, 2 * open); }
        if (open > close) { open = close = 0; }
    }

    return best;
}

void test(const string& label, const string& s, int want) {
    cout << label << (longestValidParentheses(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", "(()", 2);
    test("lc ex2", ")()())", 4);
    test("empty", "", 0);
    test("nested", "()(())", 6);
}

// follow-up:
// 1. O(1) extra space -> longestValidCounter: two counters, one pass in each direction
