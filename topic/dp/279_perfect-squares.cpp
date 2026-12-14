// LC 279 Perfect Squares (Medium) — unbounded knapsack
// return the fewest perfect squares (1, 4, 9, ...) that sum to n
//
// clarify:
// n range -> 1..1e4 (LC), n = 0 would give 0
// a square may be used more than once
// return value -> the count, not the squares

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::min;
using std::string;
using std::vector;

// core idea: dp[i] = 1 + min of dp[i - j*j] over every square that fits
// T: O(n * sqrt(n)), S: O(n)
int numSquares(int n) {
    // dp[i] = fewest squares summing to i; n is a safe start since i ones always work
    vector<int> dp(n + 1, n);
    dp[0] = 0;

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j * j <= i; j++) {
            dp[i] = min(dp[i], dp[i - j * j] + 1);
        }
    }

    return dp[n];
}

void test(const string& label, int n, int want) {
    cout << label << (numSquares(n) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("sum-of-three", 12, 3);
    test("is-square", 16, 1);
    test("needs-four", 7, 4);
    test("one", 1, 1);
}
