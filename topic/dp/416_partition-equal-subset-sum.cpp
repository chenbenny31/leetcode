// LC 416 Partition Equal Subset Sum (Medium) — 0/1 knapsack
// can nums be split into two subsets with equal sums?
//
// clarify:
// odd total -> false
// values -> positive (LC), negatives would break the dp index
// empty nums -> true, two empty subsets
// overflow -> fits int under LC limits (200 values <= 100)

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: does some subset reach total / 2
// T: O(n * sum), S: O(sum)
bool canPartition(const vector<int>& nums) {
    int total = 0;
    for (int x : nums) {
        total += x;
    }

    if (total % 2 != 0) { return false; }
    int half = total / 2;
    vector<bool> dp(half + 1, false);   // dp[s] = some subset of items so far sums to s
    dp[0] = true;

    for (int x : nums) {
        // high to low: dp[s - x] is still the row before x, so x is used at most once
        for (int s = half; s >= x; s--) {
            if (dp[s - x]) { dp[s] = true; }
        }
    }

    return dp[half];
}

void test(const string& label, const vector<int>& nums, bool want) {
    cout << label << (canPartition(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("split", {3, 1, 1, 3}, true);
    test("odd-total", {1, 2, 4}, false);
    test("unreachable", {1, 1, 6}, false);
}
