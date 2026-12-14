// LC 16 3Sum Closest (Medium) — sort + fix one + two pointers
// return the sum of 3 nums (distinct idx) that is closest to target
//
// clarify:
// fewer than 3 nums -> assume n >= 3
// two sums equally close -> assume the answer is unique
// overflow -> values are small, sums fit in int
// may modify input? -> sort a copy here

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cstdlib>

using std::cout;
using std::string;
using std::vector;
using std::sort;
using std::abs;

// core idea: same loops as 3Sum; keep the sum with min |sum - target|
// T: O(n^2), S: O(n) for the copy
int threeSumClosest(vector<int> nums, int target) {
    sort(nums.begin(), nums.end());
    int best = nums[0] + nums[1] + nums[2];
    int n = nums.size();
    for (int i = 0; i < n - 2; i++) {
        int left = i + 1;
        int right = n - 1;
        while (left < right) {
            int sum = nums[i] + nums[left] + nums[right];
            if (abs(sum - target) < abs(best - target)) { best = sum; }
            if (sum < target) {
                left++;
            } else if (sum > target) {
                right--;
            } else {
                return target;
            }
        }
    }
    return best;
}

void test(const string& label, const vector<int>& nums, int target, int want) {
    cout << label << (threeSumClosest(nums, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("near", {-1, 2, 1, -4}, 1, 2);
    test("exact", {1, 2, 3, 4}, 6, 6);
    test("target-below-all", {5, 6, 7, 8}, 0, 18);
    return 0;
}
