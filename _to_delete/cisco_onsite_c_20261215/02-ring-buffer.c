// Ring buffer between a serial RX interrupt (one producer) and the main loop (one
// consumer). put() runs in the ISR and returns 0 when full (the byte is dropped).
// get() runs in the main loop and returns 0 when empty. Single core, no OS.
#include <stdio.h>
#include <stdint.h>

// SIZE must be a power of 2 so that "& MASK" replaces "% SIZE"
#define SIZE 8
#define MASK (SIZE - 1)

typedef struct {
    uint8_t data[SIZE];
    // head = total bytes ever written; only the ISR changes it
    volatile uint32_t head;
    // tail = total bytes ever read; only the main loop changes it
    volatile uint32_t tail;
} Ring;

// Free-running counters: bytes stored = head - tail, correct even after the
// counters wrap past UINT32_MAX (unsigned subtraction). T: O(1).
int put(Ring *r, uint8_t b) {
    if (r->head - r->tail == SIZE) { return 0; }
    r->data[r->head & MASK] = b;
    // publish the index only after the byte is in place
    r->head++;
    return 1;
}

int get(Ring *r, uint8_t *out) {
    if (r->head == r->tail) { return 0; }
    *out = r->data[r->tail & MASK];
    r->tail++;
    return 1;
}

void check(int ok, const char *label) {
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    Ring r = {0};
    uint8_t b = 0;
    check(get(&r, &b) == 0, "empty");

    int ok = 1;
    for (int i = 0; i < SIZE; i++) {
        ok = ok && put(&r, (uint8_t)i);
    }
    check(ok && put(&r, 99) == 0, "full-drops");
    check(get(&r, &b) == 1 && b == 0, "fifo");
    check(put(&r, 8) == 1, "slot-reused");

    Ring w = {0};
    w.head = UINT32_MAX - 1;
    w.tail = UINT32_MAX - 1;
    uint8_t x = 0;
    uint8_t y = 0;
    uint8_t z = 0;
    ok = put(&w, 1) && put(&w, 2) && put(&w, 3);
    ok = ok && get(&w, &x) && get(&w, &y) && get(&w, &z);
    check(ok && x == 1 && y == 2 && z == 3 && w.head == w.tail, "counter-wraps");
    return 0;
}

// follow-up:
// 1. size not a power of 2 -> index with % SIZE and keep a separate count
// 2. several producers -> disable interrupts (or take a lock) around put
// 3. multicore -> C11 atomics: store head with release, load it with acquire
// 4. overwrite oldest instead of dropping -> when full, tail++ before writing
