// LC 494 Target Sum (Medium) — subset-sum count
// count the ways to put + or - before each number of nums so the expression equals
// target
//
// clarify:
// zeros -> +0 and -0 count as two ways
// |target| > total or wrong parity -> 0
// values -> non-negative (LC), needed for the subset-sum form

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: the + group sums to (total + target) / 2; count such subsets
// T: O(n * sum), S: O(sum)
int findTargetSumWays(const vector<int>& nums, int target) {
    int total = 0;
    for (int x : nums) {
        total += x;
    }

    int diff = total + target;
    if (diff < 0 || diff % 2 != 0) { return 0; }
    int want = diff / 2;
    // dp[s] = number of subsets of items so far summing to s
    vector<int> dp(want + 1, 0);
    dp[0] = 1;

    for (int x : nums) {
        // high to low so each item is used at most once; a 0 doubles every count
        for (int s = want; s >= x; s--) {
            dp[s] += dp[s - x];
        }
    }

    return dp[want];
}

void test(const string& label, const vector<int>& nums, int target, int want) {
    cout << label << (findTargetSumWays(nums, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("zero-sum", {1, 1}, 0, 2);
    test("zeros", {0, 1}, 1, 2);
    test("too-big", {1, 2}, 5, 0);
    test("odd-parity", {1, 2}, 0, 0);
}
