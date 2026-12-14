// LC 1249 Minimum Remove to Make Valid Parentheses (Medium) — stack of indices
// remove the fewest '(' or ')' so the string becomes valid; return any valid result
//
// clarify:
// input chars -> lowercase letters and parentheses (LC); '*' is used as the drop mark
// which parens go -> each ')' with no open '(' and each '(' never closed
// nothing survives, e.g. "))((" -> return ""
// several valid answers -> any is accepted; the tests expect the one built here

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: stack the '(' indices; mark every unmatched paren, then drop the marks
// T: O(n), S: O(n)
string minRemoveToMakeValid(string s) {
    int n = s.size();
    vector<int> open;   // indices of '(' not matched yet
    for (int i = 0; i < n; i++) {
        if (s[i] == '(') {
            open.push_back(i);
        } else if (s[i] == ')') {
            if (open.empty()) {
                s[i] = '*';
            } else {
                open.pop_back();
            }
        }
    }

    for (int i : open) {
        s[i] = '*';
    }

    string result;
    for (char c : s) {
        if (c != '*') { result += c; }
    }

    return result;
}

void test(const string& label, const string& s, const string& want) {
    cout << label << (minRemoveToMakeValid(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("extra-close", "a)b(c)d", "ab(c)d");
    test("extra-open", "(a(b)", "a(b)");
    test("all-bad", "))((", "");
    test("already-valid", "(a)b", "(a)b");
}
