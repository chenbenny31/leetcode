// LC 122 Best Time to Buy and Sell Stock II (Medium) — 2-state DP
// max profit from any number of trades, holding at most one share at a time
//
// clarify:
// empty prices -> not expected (LC: n >= 1), prices[0] is read
// sell and buy again on the same day -> allowed, costs nothing
// never profitable -> 0
// overflow -> fits int under LC limits (3e4 days, price <= 1e4)

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::max;
using std::string;
using std::vector;

// core idea: keep the best profit with and without a share, update day by day
// T: O(n), S: O(1)
int maxProfit(const vector<int>& prices) {
    int n = prices.size();
    // cash = best profit holding nothing, hold = best profit holding a share
    int cash = 0, hold = -prices[0];

    for (int i = 1; i < n; i++) {
        cash = max(cash, hold + prices[i]);
        hold = max(hold, cash - prices[i]);
    }

    return cash;
}

void test(const string& label, const vector<int>& prices, int want) {
    cout << label << (maxProfit(prices) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-trades", {1, 5, 3, 6}, 7);
    test("falling", {5, 4, 3}, 0);
    test("single-day", {7}, 0);
}
