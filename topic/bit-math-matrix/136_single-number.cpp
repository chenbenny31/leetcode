// LC 136 Single Number (Easy) — XOR
// the element appearing once among pairs, in O(n) time and O(1) space
//
// clarify:
// others -> assumed to appear exactly twice
// negatives -> fine, XOR works on the bit pattern
// empty input -> 0

#include <iostream>
#include <string>
#include <vector>

using std::cout;
using std::string;
using std::vector;

// core idea: XOR everything: equal pairs cancel and 0 ^ x = x
// T: O(n), S: O(1)
int singleNumber(vector<int>& nums) {
    int res = 0;
    for (int x : nums) { res ^= x; }
    return res;
}

void test(const string& label, vector<int> nums, int want) {
    cout << label << (singleNumber(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {4, 9, 4}, 9);
    test("alone", {7}, 7);
    test("negative", {-3, 5, 5, 8, 8}, -3);
}
