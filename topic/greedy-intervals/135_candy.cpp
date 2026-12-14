// LC 135 Candy (Hard) — two passes
// each child gets >= 1 candy and more than any lower-rated neighbor; return the min total
//
// clarify:
// equal neighbors -> no rule between them; either may get fewer
// empty ratings -> 0
// total overflows int? -> no at the given limits (n <= 2e4)

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: left pass fixes the left-neighbor rule, right pass the right one; take max
// T: O(n), S: O(n)
int candy(const vector<int>& ratings) {
    int n = ratings.size();
    vector<int> candies(n, 1);   // candies[i] = candies given to child i
    for (int i = 1; i < n; i++) {
        if (ratings[i] > ratings[i - 1]) { candies[i] = candies[i - 1] + 1; }
    }

    for (int i = n - 2; i >= 0; i--) {
        if (ratings[i] > ratings[i + 1]) {
            candies[i] = max(candies[i], candies[i + 1] + 1);
        }
    }

    int total = 0;
    for (int c : candies) { total += c; }
    return total;
}

void test(const string& label, const vector<int>& ratings, int want) {
    cout << label << (candy(ratings) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("valley", {1, 0, 2}, 5);
    test("peak", {1, 2, 3, 1}, 7);
    test("equal", {2, 2}, 2);
    test("empty", {}, 0);
}
