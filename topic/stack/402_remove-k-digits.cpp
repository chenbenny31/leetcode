// LC 402 Remove K Digits (Medium) — greedy monotonic stack
// remove k digits from num to leave the smallest possible number
//
// clarify:
// leading zeros -> stripped from the result
// nothing left -> return "0"
// k >= num of digits -> return "0"
// long num -> handled as a string, never converted to an int

#include <iostream>
#include <string>

using std::cout;
using std::string;

// core idea: while k > 0, pop a bigger digit that sits before a smaller one
// T: O(n), S: O(n)
string removeKdigits(const string& num, int k) {
    string stk;   // kept digits, non-decreasing from bottom to top

    for (char c : num) {
        while (k > 0 && !stk.empty() && stk.back() > c) {
            stk.pop_back();
            k--;
        }
        stk.push_back(c);
    }

    // leftover removals come off the largest end of a non-decreasing string
    while (k > 0 && !stk.empty()) {
        stk.pop_back();
        k--;
    }

    int n = stk.size();
    int start = 0;
    while (start < n && stk[start] == '0') { start++; }
    if (start == n) { return "0"; }
    return stk.substr(start);
}

void test(const string& label, const string& num, int k, const string& want) {
    cout << label << (removeKdigits(num, k) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("drop-peaks", "3142", 2, "12");
    test("leading-zeros", "10200", 1, "200");
    test("remove-all", "12", 2, "0");
    test("increasing-trim-tail", "1234", 1, "123");
}
