// LC 271 Encode and Decode Strings (Medium) — length prefix
// encode a list of strs into one str and decode it back exactly
//
// clarify:
// any chars, '#' and digits included -> the len prefix keeps framing unambiguous
// empty list -> "" and back to an empty list
// empty str -> "0#", different from an empty list
// decode input -> assumed produced by encode, not validated

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;
using std::to_string;

// core idea: write len + '#' before each str
// T: O(total chars), S: O(total chars)
string encode(const vector<string>& strs) {
    string result;
    for (const string& s : strs) { result += to_string(s.size()) + "#" + s; }

    return result;
}

// core idea: read digits up to '#', then copy len chars without looking at them
// T: O(total chars), S: O(total chars)
vector<string> decode(const string& s) {
    vector<string> result;
    int n = s.size();
    int i = 0;

    while (i < n) {
        int len = 0;
        while (s[i] != '#') {
            len = len * 10 + (s[i] - '0');
            i++;
        }

        i++;   // skip '#'
        result.push_back(s.substr(i, len));
        i += len;
    }

    return result;
}

void test(const string& label, const vector<string>& strs, const string& want) {
    cout << label << (encode(strs) == want ? " PASS\n" : " FAIL\n");
}

void testRoundTrip(const string& label, const vector<string>& strs) {
    cout << label << (decode(encode(strs)) == strs ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {"lint", "code"}, "4#lint4#code");
    testRoundTrip("tricky chars", {"", "#", "12#ab"});
    testRoundTrip("empty list", {});
}
