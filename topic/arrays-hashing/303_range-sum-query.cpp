// LC 303 Range Sum Query - Immutable (Easy) — prefix sums
// sumRange(left, right): sum of nums[left..right], both ends included; nums never changes
//
// clarify:
// many queries? -> yes, so precompute once
// 0 <= left <= right < n -> yes, no bounds checks
// sum overflow -> assume fits in int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: sum(left..right) = prefix[right + 1] - prefix[left]
// T: O(n) build, O(1) per query, S: O(n)
class NumArray {
    // prefix[i] = sum of the first i values
    vector<int> prefix;

public:
    NumArray(const vector<int>& nums) : prefix(nums.size() + 1, 0) {
        int n = nums.size();
        for (int i = 0; i < n; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
        }
    }

    int sumRange(int left, int right) {
        return prefix[right + 1] - prefix[left];
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    NumArray sums({-2, 0, 3, -5, 2});
    check(sums.sumRange(0, 2) == 1, "from-start");
    check(sums.sumRange(2, 4) == 0, "to-end");
    check(sums.sumRange(3, 3) == -5, "one-element");
    return 0;
}
