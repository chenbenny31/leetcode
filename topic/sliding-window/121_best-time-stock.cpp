// LC 121 Best Time to Buy and Sell Stock (Easy) — running min, one pass
// prices[i] = price on day i; buy once, sell on a later day; return max profit, 0 if none
//
// clarify:
// prices non-empty -> prices[0] is safe
// sell strictly after buy -> same day = profit 0
// at most one transaction -> yes
// profit fits in int -> yes

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::min;
using std::max;

// core idea: sell today against the cheapest earlier day; keep the best profit
// T: O(n), S: O(1)
int maxProfit(const vector<int>& prices) {
    // cheapest price seen so far
    int minPrice = prices[0];
    int best = 0;
    for (int price : prices) {
        best = max(best, price - minPrice);
        minPrice = min(minPrice, price);
    }
    return best;
}

void test(const string& label, const vector<int>& prices, int want) {
    cout << label << (maxProfit(prices) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("basic", {3, 1, 4, 2}, 3);
    test("late-min", {2, 5, 1, 3}, 3);
    test("falling", {3, 2, 1}, 0);
    test("one-day", {5}, 0);
    return 0;
}
