// LC 338 Counting Bits (Easy) — DP on the shifted value
// for each i in [0, n], the num of 1 bits in i
//
// clarify:
// output shape -> n + 1 entries
// n = 0 -> {0}
// negative n -> assumed never

#include <iostream>
#include <string>
#include <vector>

using std::cout;
using std::string;
using std::vector;

// core idea: bits[i] = bits[i / 2] + the lowest bit of i
// T: O(n), S: O(n) for the output
vector<int> countBits(int n) {
    vector<int> bits(n + 1, 0);   // bits[i] = number of set bits in i
    for (int i = 1; i <= n; i++) {
        bits[i] = bits[i >> 1] + (i & 1);
    }
    return bits;
}

void test(const string& label, int n, const vector<int>& want) {
    cout << label << (countBits(n) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("zero", 0, {0});
    test("eight", 8, {0, 1, 1, 2, 1, 2, 2, 3, 1});
}
