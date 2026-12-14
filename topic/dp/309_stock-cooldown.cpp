// LC 309 Best Time to Buy and Sell Stock with Cooldown (Medium) — 3-state DP
// max profit from any number of trades, one share at a time, and no buying the day
// after a sell
//
// clarify:
// cooldown -> no buy on the day right after a sell
// empty prices -> 0
// never profitable -> 0
// still holding at the end -> not counted

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <climits>

using std::cout;
using std::max;
using std::string;
using std::vector;

// core idea: states hold / sold / rest, each computed from yesterday's values
// T: O(n), S: O(1)
int maxProfit(const vector<int>& prices) {
    int hold = INT_MIN;   // best profit while holding a share
    int sold = 0;         // best profit if we sold today (tomorrow is the cooldown)
    int rest = 0;         // best profit with no share and free to buy today

    for (int p : prices) {
        int newHold = max(hold, rest - p);
        int newSold = hold + p;
        int newRest = max(rest, sold);

        hold = newHold;
        sold = newSold;
        rest = newRest;
    }

    return max(sold, rest);
}

void test(const string& label, const vector<int>& prices, int want) {
    cout << label << (maxProfit(prices) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("cooldown-bites", {2, 5, 0, 3}, 3);
    test("rise", {1, 2, 3}, 2);
    test("fall", {3, 2, 1}, 0);
    test("empty", {}, 0);
}
