// 04 · Register Bit Ops (Cisco embedded, Easy) — masks on a 32-bit register
// (1) set / clear / toggle / test bit i of a register
// (2) read the field of `width` bits starting at bit `pos`; write a value into it
// (3) access MMIO safely for the stated register and interrupt rules
// (4) test powers of two, count or reverse bits, and reverse byte order
//
// clarify:
// bit 0 -> least significant bit
// bit idx and pos in 0..31, width in 1..32, pos + width <= 32 -> assume valid
// value wider than the field -> extra high bits are dropped
// return the new value or write through a pointer -> return (see follow-up for MMIO)

#include <iostream>
#include <string>
#include <cstdint>

using std::cout;
using std::string;
using std::uint32_t;
using std::uintptr_t;

// ==================== (1) ====================
// set / clear / toggle / test bit i

// core idea: one mask bit selects the bit to set, clear, toggle, or test
// T: O(1), S: O(1)
uint32_t bitMask(int index) { return uint32_t{1} << index; }
uint32_t setBit(uint32_t reg, int index) { return reg | bitMask(index); }
uint32_t clearBit(uint32_t reg, int index) { return reg & ~bitMask(index); }
uint32_t toggleBit(uint32_t reg, int index) { return reg ^ bitMask(index); }
bool testBit(uint32_t reg, int index) { return (reg & bitMask(index)) != 0; }

// ==================== (2) ====================
// read / write the `width`-bit field that starts at bit `pos`

// A full-width field needs all ones without shifting by 32.
uint32_t lowMask(int width) {
    if (width == 32) { return UINT32_MAX; }
    return bitMask(width) - 1;
}

// core idea: shift the field down so the low mask keeps only its bits
// T: O(1), S: O(1)
uint32_t getField(uint32_t reg, int pos, int width) {
    return (reg >> pos) & lowMask(width);
}

// Clear the old field, truncate the new value, then place it. T: O(1), S: O(1)
uint32_t setField(uint32_t reg, int pos, int width, uint32_t value) {
    uint32_t mask = lowMask(width);
    uint32_t fieldMask = mask << pos;
    uint32_t fieldValue = (value & mask) << pos;
    return (reg & ~fieldMask) | fieldValue;
}

// ==================== (3) ====================
// Read, write, update, and acknowledge device registers with the specified semantics.

// The caller supplies a valid, aligned MMIO address for this target.
volatile uint32_t* registerAt(uintptr_t address) {
    return reinterpret_cast<volatile uint32_t*>(address);
}

// Volatile preserves explicit device accesses. T: O(1), S: O(1)
uint32_t readRegister(const volatile uint32_t* reg) { return *reg; }
void writeRegister(volatile uint32_t* reg, uint32_t value) { *reg = value; }

// Exclusive against maskable ISRs on this CPU. Hooks save and restore the IRQ state.
void setBitsWithIrqsMasked(volatile uint32_t* reg, uint32_t mask,
                           uint32_t (*saveAndDisableIrqs)(),
                           void (*restoreIrqs)(uint32_t)) {
    uint32_t irqState = saveAndDisableIrqs();
    uint32_t value = readRegister(reg);
    writeRegister(reg, value | mask);
    restoreIrqs(irqState);
}

// For a W1C status register, each one clears its bit and zero leaves the bit alone.
void clearW1cBits(volatile uint32_t* status, uint32_t mask) {
    writeRegister(status, mask);
}

// ==================== (4) ====================
// Check a power of two, count or reverse the 32 bits, or swap the four bytes.

// A nonzero power of two has one set bit. T: O(1), S: O(1)
bool isPowerOfTwo(uint32_t value) {
    return value != 0 && (value & (value - 1)) == 0;
}

// Each iteration removes the lowest set bit. T: O(num of set bits), S: O(1)
int countSetBits(uint32_t value) {
    int count = 0;
    while (value != 0) {
        value &= value - 1;
        count++;
    }
    return count;
}

// Append bits from low to high, including leading zeros. T: O(32), S: O(1)
uint32_t reverseBits(uint32_t value) {
    uint32_t reversed = 0;
    for (int index = 0; index < 32; index++) {
        reversed = (reversed << 1) | (value & 1u);
        value >>= 1;
    }
    return reversed;
}

// Move each byte to the opposite position without changing its bits. T: O(1), S: O(1)
uint32_t byteSwap32(uint32_t value) {
    return ((value & 0x000000FFu) << 24)
         | ((value & 0x0000FF00u) << 8)
         | ((value & 0x00FF0000u) >> 8)
         | ((value & 0xFF000000u) >> 24);
}

// ==================== tests ====================

void test(const string& label, uint32_t got, uint32_t want) {
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("set-low", setBit(0b1010, 0), 0b1011);
    test("set-high", setBit(0, 31), 0x80000000u);
    test("clear", clearBit(0b1010, 3), 0b0010);
    test("toggle-on", toggleBit(0b1010, 0), 0b1011);
    test("toggle-off", toggleBit(0b1010, 3), 0b0010);
    test("bit-set", testBit(0b1010, 3), true);
    test("bit-clear", testBit(0b1010, 0), false);
    return 0;
}

// follow-up:
// 1. memory-mapped register -> registerAt, readRegister, and writeRegister
// 2. why volatile -> preserve device accesses; atomicity requires its own mechanism
// 3. ISR also updates a register -> save, mask, and restore IRQs around the update
// 4. write-one-to-clear -> write the clear mask directly with clearW1cBits
// 5. power of two (LC 231) -> isPowerOfTwo checks for one set bit
// 6. count / reverse bits (LC 191 / 190) -> countSetBits and reverseBits
// 7. swap byte order -> byteSwap32 reverses the four byte positions
// 8. C mask macro -> bitMask is the function equivalent of (UINT32_C(1) << (idx))
// 9. width == 32 -> lowMask returns UINT32_MAX before the shift
