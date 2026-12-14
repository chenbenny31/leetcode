// LC 459 Repeated Substring Pattern (Easy) — find s inside s + s
// can s be built by repeating one of its substrings two or more times?
//
// clarify:
// single char -> false
// all same char, len >= 2 -> true
// empty s -> assumed not to happen (len >= 1)

#include <iostream>
#include <string>

using std::cout;
using std::string;

// core idea: s repeats a block iff s occurs in s + s at some shift in 1..n-1
// T: O(n^2) worst with string::find (O(n) with KMP), S: O(n)
bool repeatedSubstringPattern(string s) {
    int n = s.size();
    return (s + s).find(s, 1) != (size_t)n;
}

void test(const string& label, const string& s, bool want) {
    cout << label << (repeatedSubstringPattern(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("repeats", "abcabcabc", true);
    test("no-repeat", "abcab", false);
    test("single-char", "a", false);
    test("same-chars", "zzzz", true);
}
