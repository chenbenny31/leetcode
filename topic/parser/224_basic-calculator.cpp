// LC 224 Basic Calculator (Hard) — sign + stack per paren
// evaluate non-negative ints with '+', '-', '(' and ')', without eval()
//
// clarify:
// unary minus, as in "-(2+3)" -> works: num is 0 when the sign applies
// spaces -> skipped
// expression valid, parens balanced -> assumed (given)
// overflow -> int; every value stays in int range (given)

#include <iostream>
#include <vector>
#include <string>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::pair;

// core idea: running sum + sign; '(' stacks the outer state, ')' folds it back
// T: O(n), S: O(n)
int calculate(const string& s) {
    int result = 0;   // sum of finished terms at the cur depth
    int num = 0;      // num being read
    int sign = 1;     // sign in front of num
    // one entry per open paren: (result so far outside it, sign in front of it)
    vector<pair<int, int>> saved;
    for (char c : s) {
        if (c >= '0' && c <= '9') {
            num = num * 10 + (c - '0');
        } else if (c == '+' || c == '-') {
            result += sign * num;
            num = 0;
            sign = c == '+' ? 1 : -1;
        } else if (c == '(') {
            saved.push_back({result, sign});
            result = 0;
            sign = 1;
        } else if (c == ')') {
            result += sign * num;
            num = 0;
            auto [outer, outerSign] = saved.back();
            saved.pop_back();
            result = outer + outerSign * result;
        }
    }

    return result + sign * num;
}

void test(const string& label, const string& s, int want) {
    cout << label << (calculate(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("spaces", " 10 - 4 + 3 ", 9);
    test("nested", "10-(2+(3-4))", 9);
    test("unary-minus", "-(2+3)", -5);
    test("double-negate", "2-(5-6)", 3);
}
