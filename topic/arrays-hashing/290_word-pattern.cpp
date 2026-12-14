// LC 290 Word Pattern (Easy) — two hash maps, letter <-> word
// s holds words split by single spaces; true if the letters of pattern and the words
// match one to one, in order
//
// clarify:
// charset -> lowercase letters and single spaces, no leading / trailing space
// two letters, same word -> false, the mapping is a bijection
// num of words != num of letters -> false

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;

vector<string> splitWords(const string& s) {
    vector<string> words;
    string word;
    for (char c : s) {
        if (c == ' ') {
            words.push_back(word);
            word = "";
        } else {
            word += c;
        }
    }
    words.push_back(word);
    return words;
}

// core idea: each pair (letter, word) must agree with both maps
// T: O(len of s), S: O(len of s)
bool wordPattern(const string& pattern, const string& s) {
    vector<string> words = splitWords(s);
    if (words.size() != pattern.size()) { return false; }
    // letter -> its word
    unordered_map<char, string> wordOf;
    // word -> its letter
    unordered_map<string, char> letterOf;
    int n = words.size();
    for (int i = 0; i < n; i++) {
        char letter = pattern[i];
        const string& word = words[i];
        if (wordOf.count(letter) && wordOf[letter] != word) { return false; }
        if (letterOf.count(word) && letterOf[word] != letter) { return false; }
        wordOf[letter] = word;
        letterOf[word] = letter;
    }
    return true;
}

void test(const string& label, const string& pattern, const string& s, bool want) {
    cout << label << (wordPattern(pattern, s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("match", "abba", "dog cat cat dog", true);
    test("letter-two-words", "aa", "dog cat", false);
    test("word-two-letters", "ab", "dog dog", false);
    test("len-differs", "a", "dog cat", false);
    return 0;
}
