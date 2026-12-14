// LC 322 Coin Change (Medium) — unbounded knapsack
// return the fewest coins (unlimited of each denomination) that sum to amount, or -1
// if impossible
//
// clarify:
// amount 0 -> 0
// impossible -> -1
// coins -> positive, unlimited of each
// greedy by largest coin -> wrong (coins 1, 3, 4 for 6)

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::min;
using std::string;
using std::vector;

// core idea: dp[a] = 1 + min of dp[a - c] over the coins c <= a
// T: O(amount * coins), S: O(amount)
int coinChange(const vector<int>& coins, int amount) {
    // dp[a] = fewest coins summing to a; amount + 1 means unreachable
    vector<int> dp(amount + 1, amount + 1);
    dp[0] = 0;

    for (int a = 1; a <= amount; a++) {
        for (int c : coins) {
            if (c <= a) { dp[a] = min(dp[a], dp[a - c] + 1); }
        }
    }

    return dp[amount] > amount ? -1 : dp[amount];
}

void test(const string& label, const vector<int>& coins, int amount, int want) {
    cout << label << (coinChange(coins, amount) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("greedy-fails", {1, 3, 4}, 6, 2);
    test("impossible", {2}, 3, -1);
    test("zero", {5}, 0, 0);
}
