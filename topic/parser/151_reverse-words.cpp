// LC 151 Reverse Words in a String (Medium) — scan from the back
// reverse the word order of s, dropping extra spaces
//
// clarify:
// leading, trailing, repeated spaces -> dropped; one space between words
// empty or all spaces -> ""
// separator -> only ' '; every other char belongs to a word

#include <iostream>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::reverse;

// core idea: scan from the back and append each word found
// T: O(n), S: O(n)
string reverseWords(string s) {
    int n = s.size();
    string res;
    int i = n - 1;

    while (i >= 0) {
        if (s[i] == ' ') {
            i--;
            continue;
        }

        int end = i;   // last char of the word
        while (i >= 0 && s[i] != ' ') {
            i--;
        }

        if (!res.empty()) { res += ' '; }
        res += s.substr(i + 1, end - i);
    }

    return res;
}

// core idea: reverse all, then reverse each word back while compacting left
// T: O(n), S: O(1)
void reverseWordsInPlace(string& s) {
    reverse(s.begin(), s.end());
    int n = s.size(), w = 0;   // w = write position
    for (int i = 0; i < n; i++) {
        if (s[i] == ' ') { continue; }
        if (w > 0) {
            s[w] = ' ';
            w++;
        }

        int start = w;
        while (i < n && s[i] != ' ') {
            s[w] = s[i];
            w++;
            i++;
        }

        reverse(s.begin() + start, s.begin() + w);
    }

    s.resize(w);
}

void test(const string& label, const string& s, const string& want) {
    cout << label << (reverseWords(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("three-words", "red green blue", "blue green red");
    test("extra-spaces", "  a   bc  ", "bc a");
    test("one-word", "hello", "hello");
}

// follow-up:
// 1. O(1) extra space, mutable str -> reverseWordsInPlace: reverse all, then each word
