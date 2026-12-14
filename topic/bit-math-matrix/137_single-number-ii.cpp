// LC 137 Single Number II (Medium) — bit counts mod 3
// the element appearing once among triples, in O(n) time and O(1) space
//
// clarify:
// others -> assumed to appear exactly three times
// negatives -> bits are read through unsigned and the result cast back
// width -> 32-bit ints

#include <iostream>
#include <string>
#include <vector>

using std::cout;
using std::string;
using std::vector;

// core idea: triples add a multiple of 3 to a bit count, so count % 3 is the answer bit
// T: O(32 * n), S: O(1)
int singleNumber(vector<int>& nums) {
    unsigned res = 0;
    for (int i = 0; i < 32; i++) {
        int cnt = 0;
        for (int x : nums) { cnt += (unsigned(x) >> i) & 1; }
        if (cnt % 3 != 0) { res |= 1u << i; }
    }

    return int(res);
}

void test(const string& label, vector<int> nums, int want) {
    cout << label << (singleNumber(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {5, 2, 5, 5}, 2);
    test("negative", {-4, 6, 6, 6}, -4);
    test("alone", {9}, 9);
    test("negative-triples", {-1, -1, -1, 3}, 3);
}
