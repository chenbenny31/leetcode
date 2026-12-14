// LC 31 Next Permutation (Medium) — find the last dip
// rearrange nums in place into the next lexicographic permutation
//
// clarify:
// already the largest -> wraps to ascending order
// dup values -> ok, both scans step over equal ones
// empty nums -> assumed not to happen (len >= 1)
// extra space -> O(1), in place

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::swap;
using std::reverse;

// core idea: raise the last dip nums[i] as little as possible, then sort the suffix up
// T: O(n), S: O(1)
void nextPermutation(vector<int>& nums) {
    int n = nums.size();
    int i = n - 2;
    while (i >= 0 && nums[i] >= nums[i + 1]) { i--; }
    if (i >= 0) {
        int j = n - 1;
        // rightmost element > nums[i] = the smallest one bigger than it in the suffix
        while (nums[j] <= nums[i]) { j--; }
        swap(nums[i], nums[j]);
    }

    // suffix is still non-increasing after the swap; i = -1 reverses the whole array
    reverse(nums.begin() + (i + 1), nums.end());
}

void test(const string& label, vector<int> nums, const vector<int>& want) {
    nextPermutation(nums);
    cout << label << (nums == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {1, 2, 3}, {1, 3, 2});
    test("wrap around", {3, 2, 1}, {1, 2, 3});
    test("duplicates", {1, 1, 5}, {1, 5, 1});
    test("reverse suffix", {1, 3, 2}, {2, 1, 3});
}
