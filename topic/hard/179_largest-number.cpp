// LC 179 Largest Number (Medium) — sort by concatenation
// arrange non-negative ints to form the largest num, returned as a str
//
// clarify:
// all zeros -> "0", not "00"
// result past any int type -> ok, it is built as a str
// empty input -> not allowed (n >= 1); strs[0] is read

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::sort;
using std::to_string;

// core idea: put a before b when a + b > b + a
// T: O(n log n * L) for L-digit nums, S: O(n * L)
string largestNumber(vector<int>& nums) {
    vector<string> strs;   // decimal text of each num
    for (int x : nums) { strs.push_back(to_string(x)); }
    // same as a * 10^|b| + b > b * 10^|a| + a: a strict weak order, safe to sort
    sort(strs.begin(), strs.end(), [](const string& a, const string& b) {
        return a + b > b + a;
    });

    // all zeros sort to the front, so a leading "0" means the answer is just "0"
    if (strs[0] == "0") { return "0"; }
    string result;
    for (const auto& s : strs) { result += s; }
    return result;
}

void test(const string& label, vector<int> nums, const string& want) {
    cout << label << (largestNumber(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("prefix-order", {8, 89, 898}, "898988");
    test("same-prefix", {12, 121}, "12121");
    test("all-zeros", {0, 0}, "0");
    test("single", {10}, "10");
}
