// LC 680 Valid Palindrome II (Easy) — two pointers, one skip
// can the string become a palindrome after deleting at most one character?
//
// clarify:
// already a palindrome -> true, the deletion is optional
// empty or one char -> true
// case / punctuation -> compared as is (LC: lowercase letters only)

#include <iostream>
#include <string>

using std::cout;
using std::string;

// two pointers inward over s[lo..hi]
// T: O(hi - lo), S: O(1)
bool isPalindrome(const string& s, int lo, int hi) {
    while (lo < hi) {
        if (s[lo] != s[hi]) { return false; }
        lo++;
        hi--;
    }
    return true;
}

// core idea: at the first mismatch delete one of the two chars and check the rest
// T: O(n), S: O(1)
bool validPalindrome(const string& s) {
    int n = s.size();
    int lo = 0;
    int hi = n - 1;

    while (lo < hi) {
        if (s[lo] != s[hi]) {
            return isPalindrome(s, lo + 1, hi) || isPalindrome(s, lo, hi - 1);
        }
        lo++;
        hi--;
    }

    return true;
}

void test(const string& label, const string& s, bool want) {
    cout << label << (validPalindrome(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("delete-right", "abbca", true);
    test("delete-left", "acbba", true);
    test("already", "aba", true);
    test("two-away", "abc", false);
}
