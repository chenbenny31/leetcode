// LC 18 4Sum (Medium) — sort + fix two + two pointers
// return all unique quadruplets of values (distinct idx) that sum to target
//
// clarify:
// dup quadruplets in output -> not allowed, skip equal values
// overflow -> values up to 1e9, so sum in long long
// fewer than 4 nums -> empty
// output order -> any

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::sort;

// core idea: sort, fix the two smallest, close two pointers on the rest
// T: O(n^3), S: O(n) for the copy + output
vector<vector<int>> fourSum(vector<int> nums, int target) {
    sort(nums.begin(), nums.end());
    // quadruplets, each ascending
    vector<vector<int>> result;
    int n = nums.size();
    for (int i = 0; i < n - 3; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) { continue; }
        for (int j = i + 1; j < n - 2; j++) {
            // j > i + 1: the first j may equal nums[i]
            if (j > i + 1 && nums[j] == nums[j - 1]) { continue; }
            int left = j + 1;
            int right = n - 1;
            while (left < right) {
                long long sum = 1LL * nums[i] + nums[j] + nums[left] + nums[right];
                if (sum < target) {
                    left++;
                } else if (sum > target) {
                    right--;
                } else {
                    result.push_back({nums[i], nums[j], nums[left], nums[right]});
                    left++;
                    right--;
                    while (left < right && nums[left] == nums[left - 1]) {
                        left++;
                    }
                }
            }
        }
    }
    return result;
}

void test(const string& label, const vector<int>& nums, int target,
          const vector<vector<int>>& want) {
    cout << label << (fourSum(nums, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("basic", {1, 0, -1, 0, -2, 2}, 0,
         {{-2, -1, 1, 2}, {-2, 0, 0, 2}, {-1, 0, 0, 1}});
    test("all-same", {2, 2, 2, 2, 2}, 8, {{2, 2, 2, 2}});
    test("overflow", {1000000000, 1000000000, 1000000000, 1000000000}, -294967296, {});
    test("too-few", {1, 2, 3}, 6, {});
    return 0;
}

// follow-up:
// 1. kSum -> recurse, fix one value per level with dup skips; two pointers at k = 2
