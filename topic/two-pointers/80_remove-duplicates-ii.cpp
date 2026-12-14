// LC 80 Remove Duplicates from Sorted Array II (Medium) — read / write pointers
// sorted nums: keep each value at most twice, in place; return the new len
//
// clarify:
// input sorted -> yes
// extra space -> O(1)
// content past the new len -> ignored
// empty array -> 0

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: keep a value unless it equals the one written 2 places back
// T: O(n), S: O(1)
int removeDuplicates(vector<int>& nums) {
    // len of the kept prefix, also the next write idx
    int write = 0;
    for (int num : nums) {
        if (write < 2 || num != nums[write - 2]) {
            nums[write] = num;
            write++;
        }
    }
    return write;
}

// want = the kept prefix
void test(const string& label, vector<int> nums, const vector<int>& want) {
    int len = removeDuplicates(nums);
    nums.resize(len);
    cout << label << (nums == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("triple", {1, 1, 1, 2, 2, 3}, {1, 1, 2, 2, 3});
    test("long-run", {0, 0, 0, 0, 1}, {0, 0, 1});
    test("no-change", {4, 5}, {4, 5});
    test("empty", {}, {});
    return 0;
}

// follow-up:
// 1. keep at most k copies -> compare with nums[write - k], condition write < k
