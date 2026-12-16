// Growing list / dynamic array (Cisco question bank, PracHub 2026-11), in C11.
// add appends; insert(i) needs 0 <= i <= size; get / set / remove need 0 <= i < size;
// a full buffer doubles before add / insert. Bad index -> return -1 (C has no
// IndexError); success -> 0. Values are ints.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    // data[0..size) = the elements; cap = slots allocated
    int *data;
    int size;
    int cap;
} List;

int list_init(List *l, int cap) {
    l->data = malloc(sizeof(int) * cap);
    l->size = 0;
    l->cap = cap;
    return l->data == NULL ? -1 : 0;
}

// Double with realloc; keep the old buffer if realloc fails. Amortized O(1) per add.
static int grow(List *l) {
    int *bigger = realloc(l->data, sizeof(int) * l->cap * 2);
    if (bigger == NULL) { return -1; }
    l->data = bigger;
    l->cap *= 2;
    return 0;
}

// Check the index BEFORE growing, then shift right with memmove (overlap-safe). O(n).
int list_insert(List *l, int idx, int value) {
    if (idx < 0 || idx > l->size) { return -1; }
    if (l->size == l->cap && grow(l) != 0) { return -1; }
    memmove(&l->data[idx + 1], &l->data[idx], sizeof(int) * (l->size - idx));
    l->data[idx] = value;
    l->size++;
    return 0;
}

int list_add(List *l, int value) {
    return list_insert(l, l->size, value);
}

int list_get(const List *l, int idx, int *out) {
    if (idx < 0 || idx >= l->size) { return -1; }
    *out = l->data[idx];
    return 0;
}

int list_set(List *l, int idx, int value) {
    if (idx < 0 || idx >= l->size) { return -1; }
    l->data[idx] = value;
    return 0;
}

// Shift left over the removed slot. O(n).
int list_remove(List *l, int idx, int *out) {
    if (idx < 0 || idx >= l->size) { return -1; }
    *out = l->data[idx];
    memmove(&l->data[idx], &l->data[idx + 1], sizeof(int) * (l->size - idx - 1));
    l->size--;
    return 0;
}

void list_free(List *l) {
    free(l->data);
    l->data = NULL;
    l->size = 0;
    l->cap = 0;
}

void check(int ok, const char *label) {
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    List l;
    list_init(&l, 2);
    list_add(&l, 1);
    list_add(&l, 2);
    check(l.cap == 2, "no-grow-until-full");
    list_add(&l, 3);
    check(l.cap == 4 && l.size == 3, "doubles");

    list_insert(&l, 0, 0);
    list_insert(&l, 4, 4);
    int v = 0;
    list_get(&l, 0, &v);
    check(v == 0 && l.size == 5 && l.cap == 8, "insert-front-and-end");

    int gone = 0;
    list_remove(&l, 1, &gone);
    list_get(&l, 1, &v);
    check(gone == 1 && v == 2 && l.size == 4, "remove-shifts-left");

    check(list_get(&l, 4, &v) == -1 && list_insert(&l, 6, 9) == -1, "bad-index");
    list_set(&l, 0, 9);
    list_get(&l, 0, &v);
    check(v == 9, "set");
    list_free(&l);
    return 0;
}

// follow-up:
// 1. shrink -> halve when size drops to cap / 4 (cap / 2 would thrash at the edge)
// 2. O(1) insert(0) / remove(0) -> circular buffer: head index + (head + i) % cap
// 3. many threads -> one mutex around every operation; readers still need it (realloc)
