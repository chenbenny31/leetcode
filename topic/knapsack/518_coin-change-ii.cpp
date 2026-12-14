// LC 518 Coin Change II (Medium) — count combinations DP
// count the combinations of coins (each reusable) that sum to amount
//
// clarify:
// order -> ignored: 1+2 and 2+1 are one way
// amount 0 -> 1 (the empty pick)
// amount unreachable -> 0
// coins -> distinct and positive, assumed (given)

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: coins outer, amounts ascending: each multiset built in one coin order
// T: O(amount * n), S: O(amount)
int change(int amount, const vector<int>& coins) {
    // unsigned: counts for other amounts may wrap; the answer itself fits int
    vector<unsigned> ways(amount + 1, 0);   // ways[a] = combinations summing to a
    ways[0] = 1;
    for (int coin : coins) {
        for (int a = coin; a <= amount; a++) {
            ways[a] += ways[a - coin];
        }
    }

    return ways[amount];
}

void test(const string& label, int amount, const vector<int>& coins, int want) {
    cout << label << (change(amount, coins) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("order-ignored", 4, {1, 2}, 3);
    test("impossible", 3, {2}, 0);
    test("zero-amount", 0, {7}, 1);
}
