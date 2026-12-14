// LC 8 String to Integer (atoi) (Medium) — one pass with clamping
// parse leading spaces, an optional sign and digits into a 32-bit int, clamped to the
// int range
//
// clarify:
// no digits -> return 0
// chars after the digits -> ignored
// two signs, e.g. "+-1" -> return 0
// whitespace -> only ' ' is skipped, not tabs or newlines
// out of range -> INT_MAX or INT_MIN

#include <iostream>
#include <string>
#include <climits>

using std::cout;
using std::string;

// core idea: skip spaces, read the sign, build the magnitude in long long and clamp
// T: O(n), S: O(1)
int myAtoi(string s) {
    int n = s.size(), i = 0, sign = 1;
    long long val = 0;   // magnitude so far, never above ~2^31 * 10
    while (i < n && s[i] == ' ') {
        i++;
    }

    if (i < n && (s[i] == '+' || s[i] == '-')) {
        sign = s[i] == '-' ? -1 : 1;
        i++;
    }

    while (i < n && s[i] >= '0' && s[i] <= '9') {
        val = val * 10 + (s[i] - '0');
        // clamp inside the loop so val can never overflow long long
        if (sign * val > INT_MAX) { return INT_MAX; }
        if (sign * val < INT_MIN) { return INT_MIN; }
        i++;
    }

    return sign * val;
}

void test(const string& label, const string& s, int want) {
    cout << label << (myAtoi(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("sign-and-tail", "   -42abc", -42);
    test("overflow", "99999999999", INT_MAX);
    test("underflow", "-99999999999", INT_MIN);
    test("no-digits", "abc 12", 0);
}
