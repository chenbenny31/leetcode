// LC 394 Decode String (Medium) — stack of outer contexts
// expand k[encoded] into encoded repeated k times; brackets nest
//
// clarify:
// input -> assumed well formed, with digits only as repeat counts
// count with several digits -> read in full
// text outside brackets -> copied as is

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;
using std::pair;

// core idea: push (prefix, count) at '['; at ']' append the inner text count times
// T: O(n * L) for output len L (each '[' copies the prefix), S: O(n + L)
string decodeString(const string& s) {
    vector<pair<string, int>> stk;   // (text before the '[', repeat count of that '[')
    string cur;                      // text decoded so far at the current depth
    int k = 0;                       // repeat count being read

    for (char c : s) {
        if (c >= '0' && c <= '9') {
            k = k * 10 + (c - '0');
        } else if (c == '[') {
            stk.push_back({cur, k});
            cur = "";
            k = 0;
        } else if (c == ']') {
            auto [prev, times] = stk.back();
            stk.pop_back();
            for (int i = 0; i < times; i++) { prev += cur; }
            cur = prev;
        } else {
            cur += c;
        }
    }

    return cur;
}

void test(const string& label, const string& s, const string& want) {
    cout << label << (decodeString(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("flat", "2[ab]c", "ababc");
    test("nested", "2[a3[b]]", "abbbabbb");
    test("two-digit", "10[x]", "xxxxxxxxxx");
    test("no-brackets", "abc", "abc");
}
