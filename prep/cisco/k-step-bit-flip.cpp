#include <iostream>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::unordered_map;


string flipStep(string bits, long long label) {
    char want = (label % 2 == 0 ? '0' : '1');
    auto keep = bits.find(want);
    if (keep == string::npos && !bits.empty()) {
        keep = bits.size() - 1;
    }
    for (int i = 0; i < bits.size(); i++) {
        if (i != keep) {
            bits[i] = (bits[i] == '0' ? '1' : '0');
        }
    }
    return bits;
}

string simulate(string bits, long long steps) {
    for (long long label = steps; label > 0; label--) {
        bits = flipStep(bits, label);
    }
    return bits;
}

// equal bits and label parity lead to the same next state
string kStepFlip(string bits, long long steps) {
    if (bits.empty()) { return bits; }
    unordered_map<string, long long> visited[2];
    while (steps > 0) {
        auto& labels = visited[steps % 2];
        auto prev = labels.find(bits);
        if (prev != labels.end()) {
            long long period = prev->second - steps;
            return simulate(bits, steps % period);
        }

        labels[bits] = steps;
        bits = flipStep(bits, steps);
        steps--;
    }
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

