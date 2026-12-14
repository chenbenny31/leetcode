// LC 686 Repeated String Match (Medium) — repeat until b is covered
// return the fewest times a must be repeated so that b is a substring of the result,
// or -1
//
// clarify:
// b already inside a -> return 1
// b impossible, e.g. a char not in a -> return -1
// empty a -> assumed not to happen (the repeat loop would not end)

#include <iostream>
#include <string>

using std::cout;
using std::string;

// core idea: repeat a until it covers b, try once more with one extra copy, then give up
// T: O((|a| + |b|) * |b|) worst with string::find, S: O(|a| + |b|)
int repeatedStringMatch(string a, string b) {
    int times = 1;
    string s = a;   // a repeated `times` times

    while (s.size() < b.size()) {
        s += a;
        times++;
    }

    if (s.find(b) != string::npos) { return times; }
    s += a;
    if (s.find(b) != string::npos) { return times + 1; }
    return -1;
}

void test(const string& label, const string& a, const string& b, int want) {
    cout << label << (repeatedStringMatch(a, b) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("wrap-around", "abc", "cabcabca", 4);
    test("already-inside", "abcd", "bc", 1);
    test("absent-char", "abc", "abd", -1);
    test("exact", "ab", "abab", 2);
}
