// LC 772 Basic Calculator III (Hard) — recursive descent over a term stack
// evaluate an expression with + - * / and parentheses, division truncating toward zero,
// without eval()
//
// clarify:
// spaces -> skipped
// unary '-' -> works at the start of a group, not right after '*' or '/'
// invalid input / divide by zero -> assumed not to happen
// overflow -> terms and results are assumed to fit in int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// value of the group starting at i; leaves i just past its ')' or at the end
// T: O(n), S: O(n) for the recursion and the terms
int calc(const string& s, int& i) {
    int n = s.size(), num = 0;
    char op = '+';          // operator waiting in front of num
    vector<int> terms;      // signed terms of the sum at this depth
    while (i < n) {
        char c = s[i];
        i++;
        if (c >= '0' && c <= '9') {
            num = num * 10 + (c - '0');
        } else if (c == '(') {
            num = calc(s, i);
        }

        // '(' is not an operator: its value waits in num for the next operator
        bool isOp = c == '+' || c == '-' || c == '*' || c == '/' || c == ')';
        if (isOp || i == n) {
            if (op == '+') {
                terms.push_back(num);
            } else if (op == '-') {
                terms.push_back(-num);
            } else if (op == '*') {
                terms.back() *= num;
            } else if (op == '/') {
                terms.back() /= num;
            }

            op = c;
            num = 0;
            if (c == ')') { break; }
        }
    }

    int sum = 0;
    for (int t : terms) {
        sum += t;
    }

    return sum;
}

// core idea: signed terms as in LC 227; '(' recurses and the group acts as one number
// T: O(n), S: O(n)
int calculate(const string& s) {
    int i = 0;
    return calc(s, i);
}

void test(const string& label, const string& s, int want) {
    cout << label << (calculate(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("precedence", "2+3*4-6/2", 11);
    test("paren-factor", "2*(3+4)*5", 70);
    test("nested", "10-(2*(3+4)-6/(1+2))", -2);
    test("paren-end", "9/(4-1)", 3);
}
