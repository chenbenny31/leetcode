// LC 150 Evaluate Reverse Polish Notation (Medium) — operand stack
// tokens are ints or + - * /; return the value of the expression, / truncates toward 0
//
// clarify:
// input valid? -> yes, no error handling
// negative numbers -> "-3" is a number, "-" alone is the operator
// division by 0 -> never happens
// overflow -> assume every intermediate fits in int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;
using std::stoi;

// core idea: push numbers; an operator pops right then left and pushes the result
// T: O(n), S: O(n)
int evalRPN(const vector<string>& tokens) {
    // operands not yet used, latest at back
    vector<int> stk;
    for (const string& token : tokens) {
        if (token != "+" && token != "-" && token != "*" && token != "/") {
            stk.push_back(stoi(token));
            continue;
        }
        // the top is the right operand
        int right = stk.back();
        stk.pop_back();
        int left = stk.back();
        stk.pop_back();
        if (token == "+") {
            stk.push_back(left + right);
        } else if (token == "-") {
            stk.push_back(left - right);
        } else if (token == "*") {
            stk.push_back(left * right);
        } else {
            stk.push_back(left / right);
        }
    }
    return stk.back();
}

void test(const string& label, const vector<string>& tokens, int want) {
    cout << label << (evalRPN(tokens) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("nested", {"2", "1", "+", "3", "*"}, 9);
    test("operand-order", {"10", "4", "-"}, 6);
    test("truncate-to-zero", {"7", "-2", "/"}, -3);
    test("single", {"-5"}, -5);
    return 0;
}
