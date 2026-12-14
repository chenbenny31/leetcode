// LC 377 Combination Sum IV (Medium) — count sequences DP
// count the ordered sequences of nums (each reusable) that sum to target
//
// clarify:
// order -> matters: 1+2 and 2+1 both count
// nums -> distinct and positive, assumed (given)
// target unreachable -> 0
// overflow -> the answer fits int (given); other sums may wrap, so unsigned

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: target outer, nums inner, so every choice of last num counts
// T: O(target * n), S: O(target)
int combinationSum4(const vector<int>& nums, int target) {
    vector<unsigned> ways(target + 1, 0);   // ways[t] = sequences summing to t
    ways[0] = 1;
    for (int t = 1; t <= target; t++) {
        for (int x : nums) {
            if (x <= t) { ways[t] += ways[t - x]; }
        }
    }

    return ways[target];
}

void test(const string& label, const vector<int>& nums, int target, int want) {
    cout << label << (combinationSum4(nums, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("order-matters", {1, 2}, 3, 3);
    test("exact-one", {5}, 5, 1);
    test("unreachable", {3}, 2, 0);
}
