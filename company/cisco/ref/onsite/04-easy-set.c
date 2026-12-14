// Phone-screen warm-ups (Cisco 2026-11) in plain C: reverse a string in place,
// palindrome check, first character seen twice, valid parentheses ()[]{}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Two pointers swap from both ends. T: O(n), S: O(1).
void reverse(char *s) {
    int lo = 0;
    int hi = (int)strlen(s) - 1;
    while (lo < hi) {
        char tmp = s[lo];
        s[lo] = s[hi];
        s[hi] = tmp;
        lo++;
        hi--;
    }
}

// Two pointers compare from both ends. T: O(n), S: O(1).
int is_palindrome(const char *s) {
    int lo = 0;
    int hi = (int)strlen(s) - 1;
    while (lo < hi) {
        if (s[lo] != s[hi]) { return 0; }
        lo++;
        hi--;
    }
    return 1;
}

// First char whose second copy appears earliest; '\0' if none. T: O(n), S: O(1).
char first_repeated(const char *s) {
    // seen[c] = 1 once byte c has appeared
    int seen[256] = {0};
    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char c = (unsigned char)s[i];
        if (seen[c]) { return s[i]; }
        seen[c] = 1;
    }
    return '\0';
}

// Stack of open brackets in a malloc'd array. T: O(n), S: O(n).
int valid_parentheses(const char *s) {
    int n = (int)strlen(s);
    // stack[0..top) = open brackets not closed yet
    char *stack = malloc(n + 1);
    if (stack == NULL) { return 0; }
    int top = 0;
    int ok = 1;
    for (int i = 0; i < n && ok; i++) {
        char c = s[i];
        if (c == '(' || c == '[' || c == '{') {
            stack[top] = c;
            top++;
        } else {
            char open = '(';
            if (c == ']') { open = '['; }
            if (c == '}') { open = '{'; }
            if (top == 0 || stack[top - 1] != open) {
                ok = 0;
            } else {
                top--;
            }
        }
    }
    free(stack);
    return ok && top == 0;
}

void check(int ok, const char *label) {
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    char word[] = "abc";
    reverse(word);
    check(strcmp(word, "cba") == 0, "reverse");
    check(is_palindrome("racecar") && !is_palindrome("ab"), "palindrome");
    check(first_repeated("abcbad") == 'b' && first_repeated("abc") == '\0',
          "first-repeated");
    check(valid_parentheses("([]{})"), "parens-valid");
    check(!valid_parentheses("(]") && !valid_parentheses("(("), "parens-invalid");
    return 0;
}

// follow-up:
// 1. palindrome ignoring case and non-letters -> skip with isalnum, compare tolower
// 2. reverse words in a sentence -> reverse the whole string, then each word
