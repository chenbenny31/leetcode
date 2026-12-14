// LC 50 Pow(x, n) (Medium) — fast exponentiation
// x raised to the integer power n
//
// clarify:
// negative n -> (1 / x) to the power -n
// n = INT_MIN -> the exponent is held in long long
// n = 0 -> 1, even for x = 0
// x = 0 with negative n -> assumed never

#include <iostream>
#include <string>
#include <climits>
#include <cmath>

using std::cout;
using std::string;
using std::fabs;

// core idea: square x and consume the bits of n
// T: O(log n), S: O(1)
double myPow(double x, int n) {
    long long e = n;   // 64 bits so that -INT_MIN does not overflow
    if (e < 0) {
        x = 1 / x;
        e = -e;
    }

    double res = 1;

    while (e > 0) {
        if (e & 1) { res *= x; }
        x *= x;
        e >>= 1;
    }

    return res;
}

void test(const string& label, double x, int n, double want) {
    cout << label << (fabs(myPow(x, n) - want) < 1e-9 ? " PASS\n" : " FAIL\n");
}

int main() {
    test("positive", 2.0, 10, 1024.0);
    test("negative-exponent", 2.0, -2, 0.25);
    test("zero-exponent", 5.0, 0, 1.0);
    test("int-min", 1.0, INT_MIN, 1.0);
}
