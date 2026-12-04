#include <iostream>
#include <string>
#include <cstdint>

using std::cout;
using std::string;
using std::uint32_t;
using std::uintptr_t;

// mask = 1u << i; OR sets, AND ~mask clears, XOR flips

uint32_t setBit(uint32_t reg, int i) {
    return reg | (1u << i);
}

uint32_t clearBit(uint32_t reg, int i) {
    return reg & ~(1u << i);
}

uint32_t toggleBit(uint32_t reg, int i) {
    return reg ^ (1u << i);
}

bool testBit(uint32_t reg, int i) {
    return ((reg >> i) & 1u) != 0;
}

// read / write the `width`-bit field that starts at bit `pos`
uint32_t lowMask(int width) {
    if (width == 32) { return UINT32_MAX; }
    return bitMask(width) - 1;
}

uint32_t getField(uint32_t reg, int pos, int width) {
    return (reg >> pos) & lowMask(width);
}

uint32_t setField(uint32_t reg, int pos, int width, uint32_t val) {
    uint32_t mask = lowMask(width);
    uint32_t fieldMask = mask << pos;
    uint32_t fieldValue = (value & mask) << pos;
    return (reg & ~fieldMask) | fieldValue;
}

void test(const string& label, uint32_t got, uint32_t want) {
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("set-clear", setBit(clearBit(0b1010, 3), 0), 0b0011);
    test("toggle-test", testBit(toggleBit(0b1010, 3), 3), 0);
    test("get-field", getField(0xABCD1234, 8, 8), 0x12);
    test("set-field-truncates", setField(0xABCD1234, 8, 4, 0x1F), 0xABCD1F34);
    return 0;
}

// mem-map reg -> volatigle uint32_t& reg = (volatigle uint32_t*)addr
// volatile -> hardware changes the val, compiler cannot cache or drop access
// power of two -> x != 0 && (x & (x - 1)) == 0
