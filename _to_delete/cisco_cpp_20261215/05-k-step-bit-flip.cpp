// 05 · K-Step Bit Flip With Retention (Cisco phone screen 2026-11, Medium)
// Run steps labeled k down to 1. Keep the first 1 on odd labels or 0 on even labels.
// If that bit is absent, keep the last bit. Flip every other bit and return the result.
//
// clarify:
// statement reconstructed -> confirm labels count down from k
// k up to 1e9 -> count flips by parity
// k == 0 or empty str -> return the original str

#include <iostream>
#include <string>

using std::cout;
using std::string;

// Find the kept bit before changing any bits. T: O(n), S: O(n) for the returned str
string flipStep(string bits, long long label) {
    char wanted = label % 2 == 0 ? '0' : '1';
    auto keep = bits.find(wanted);
    if (keep == string::npos && !bits.empty()) { keep = bits.size() - 1; }
    for (string::size_type idx = 0; idx < bits.size(); idx++) {
        if (idx != keep) { bits[idx] = bits[idx] == '0' ? '1' : '0'; }
    }
    return bits;
}

// Use only for small k. T: O(k * n), S: O(n)
string simulate(string bits, long long steps) {
    for (long long label = steps; label > 0; label--) {
        bits = flipStep(bits, label);
    }
    return bits;
}

// core idea: an unkept bit and the target both flip, so matches stay in order.
// The last bit flips once for each earlier position kept.
// T: O(n), S: O(1) besides the returned str
string kStepFlip(string bits, long long steps) {
    if (bits.empty()) { return bits; }
    int n = bits.size();
    char want = steps % 2 == 0 ? '0' : '1';
    int kept = 0;
    for (int i = 0; i < n - 1; i++) {
        long long flips = steps;
        if (bits[i] == want && kept < steps) {
            kept++;
            flips--;
        }
        if (flips % 2) { bits[i] = bits[i] == '0' ? '1' : '0'; }
    }
    if (kept % 2) { bits.back() = bits.back() == '0' ? '1' : '0'; }
    return bits;
}

void test(const string& label, const string& bits, long long steps, const string& want) {
    cout << label << (kStepFlip(bits, steps) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-odd-step", "0101", 1, "1110");
    test("none-keeps-last", "0000", 1, "1110");
    test("even-label-then-odd", "1011", 2, "1110");
    test("cycle-with-remainder", "1011", 6, "1110");
    test("skip-odd", "0110100", 1001, simulate("0110100", 1001));
    test("skip-even", "1011", 1000, simulate("1011", 1000));
    test("zero-steps", "101", 0, "101");
    test("single-bit", "1", 1000000000LL, "1");
    test("empty", "", 1000000000LL, "");
    return 0;
}

// follow-up:
// 1. small k -> simulate each step
// 2. kept bit reaches the end -> its position stays fixed and the cycle has period 2
