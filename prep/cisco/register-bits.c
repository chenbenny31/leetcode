#include <stdint.h>
#include <stdbool.h>

uint32_t set_bit(uint32_t reg, int i) { return reg | (1u << i); }
uint32_t clear_bit(uint32_t reg, int i) { return reg & ~(1u << i); }
uint32_t toggle_bit(uint32_t reg, int i) { return reg ^ (1u << i); }
bool test_bit(uint32_t reg, int i) { return (reg >> i) & 1u; }

// lower bits are all 1's, width==32 cannot shift
uint32_t low_mask(int width) {
    if (width == 32) { return UINT32_MAX; }
    return 1u << width - 1;
}

// read start=pos, width bits
uint32_t get_field(uint32_t reg, int pos, int width) {
    return (reg >> pos) & low_mask(width);
}

// clear old, cutoff new values, then put by set
uint32_t set_field(uint32_t reg, int pos, int width, uint32_t value) {
    uint32_t mask = low_mask(width);
    return (reg & ~(mask << pos)) | ((value & mask) << pos);
}

// MMIO: volatigle ensure real reg read/write, no atomic guaranteed
void write_reg(volatile uint32_t* reg, uint32_value) { *reg = value; }
uint32_t read_reg(volatile uint32_t& reg) { return *reg; }

bool is_power_of_two(uint32_t x) {
    return x != 0 && (x & (x - 1)) == 0;
}

// x & (x - 1) drop lowest 1 per call
int count_bits(uint32_t x) {
    int count = 0;
    while (x) {
        x &= x - 1;
        count++;
    }
    return count;
}

uint32_t reverse_bits(uint32_t x) {
    uint32_t r = 0;
    for (int i = 0; i < 32; i++) {
        r = (r << 1) | (x & 1u);
        x >> 1;
    }
    return r;
}
