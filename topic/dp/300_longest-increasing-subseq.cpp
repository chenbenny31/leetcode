// LC 300 Longest Increasing Subsequence (Medium) — patience binary search
// return the length of the longest strictly increasing subsequence of nums
//
// clarify:
// strictly increasing -> equal values do not extend
// empty nums -> 0
// return value -> the length; tails is not itself a subsequence

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::lower_bound;
using std::string;
using std::vector;

// core idea: replace the first tail >= x with x, or append; len(tails) is the answer
// T: O(n log n), S: O(n)
int lengthOfLIS(const vector<int>& nums) {
    // tails[k] = smallest tail of any increasing subsequence of length k+1
    vector<int> tails;

    for (int x : nums) {
        auto it = lower_bound(tails.begin(), tails.end(), x);
        if (it == tails.end()) {
            tails.push_back(x);
        } else {
            *it = x;
        }
    }

    return tails.size();
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (lengthOfLIS(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("mixed", {5, 1, 6, 2, 7}, 3);
    test("equal", {2, 2, 2}, 1);
    test("descending", {4, 3, 2, 1}, 1);
    test("empty", {}, 0);
}
