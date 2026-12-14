// LC 22 Generate Parentheses (Medium) — backtracking with open / close counts
// return every well-formed string of n pairs of parentheses
//
// clarify:
// n >= 1 -> yes; n = 0 gives {""}
// output order -> any (this code: '(' tried first)
// output size -> Catalan(n), fine for n <= 8

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// path = prefix built so far, with open '(' and close ')' in it
void dfs(int n, int open, int close, string& path, vector<string>& result) {
    if (close == n) {
        result.push_back(path);
        return;
    }
    if (open < n) {
        path.push_back('(');
        dfs(n, open + 1, close, path, result);
        path.pop_back();
    }
    // a ')' is legal only while some '(' is unmatched
    if (close < open) {
        path.push_back(')');
        dfs(n, open, close + 1, path, result);
        path.pop_back();
    }
}

// core idea: never break validity, so every full path is an answer
// T: O(n * Catalan(n)), S: O(n) + output
vector<string> generateParenthesis(int n) {
    vector<string> result;
    string path;
    dfs(n, 0, 0, path, result);
    return result;
}

void test(const string& label, int n, const vector<string>& want) {
    cout << label << (generateParenthesis(n) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one", 1, {"()"});
    test("two", 2, {"(())", "()()"});
    test("three", 3, {"((()))", "(()())", "(())()", "()(())", "()()()"});
    return 0;
}
