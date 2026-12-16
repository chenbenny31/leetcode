// Cisco round 1 (2026-12-04), now in C. Input lines "device_id, hostname, ip, status".
// Look up a whole entry by device id. Duplicate ids keep the first entry. Malformed
// lines (not exactly 4 fields, an empty field, a non-numeric id, a field longer than
// 31 chars) are skipped. A missing id returns NULL. Assume ids fit in an int.
#include <stdio.h>
#include <string.h>

#define MAX_ENTRIES 100
#define FIELD_LEN 32

typedef struct {
    int id;
    char hostname[FIELD_LEN];
    char ip[FIELD_LEN];
    char status[FIELD_LEN];
} Entry;

typedef struct {
    // items[0..count) = valid entries in file order, one per id
    Entry items[MAX_ENTRIES];
    int count;
} Table;

// Drop trailing spaces, then end the string.
static void close_field(char *field, int len) {
    while (len > 0 && field[len - 1] == ' ') {
        len--;
    }
    field[len] = '\0';
}

// Split one line into 4 trimmed fields with a char loop; 0 if malformed. T: O(len).
int parse_line(const char *line, Entry *out) {
    // fields[f] = text of field f, built one char at a time
    char fields[4][FIELD_LEN];
    int f = 0;
    int len = 0;
    for (const char *p = line; *p != '\0' && *p != '\n'; p++) {
        if (*p == ',') {
            close_field(fields[f], len);
            f++;
            len = 0;
            if (f == 4) { return 0; }
        } else if (*p == ' ' && len == 0) {
            continue;
        } else {
            if (len == FIELD_LEN - 1) { return 0; }
            fields[f][len] = *p;
            len++;
        }
    }
    close_field(fields[f], len);
    if (f != 3) { return 0; }
    for (int i = 0; i < 4; i++) {
        if (fields[i][0] == '\0') { return 0; }
    }

    int id = 0;
    for (const char *p = fields[0]; *p != '\0'; p++) {
        if (*p < '0' || *p > '9') { return 0; }
        id = id * 10 + (*p - '0');
    }
    out->id = id;
    strcpy(out->hostname, fields[1]);
    strcpy(out->ip, fields[2]);
    strcpy(out->status, fields[3]);
    return 1;
}

// Linear scan by id. T: O(n).
Entry *find(Table *t, int id) {
    for (int i = 0; i < t->count; i++) {
        if (t->items[i].id == id) { return &t->items[i]; }
    }
    return NULL;
}

// Keep the first valid entry per id. T: O(n^2) with the linear find, S: O(n).
void load(Table *t, const char *lines[], int n) {
    t->count = 0;
    for (int i = 0; i < n; i++) {
        Entry e;
        if (!parse_line(lines[i], &e)) { continue; }
        if (find(t, e.id) != NULL) { continue; }
        if (t->count == MAX_ENTRIES) { return; }
        t->items[t->count] = e;
        t->count++;
    }
}

void check(int ok, const char *label) {
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    const char *lines[] = {
        "1, r1, 10.0.0.1, up",
        "2, r2, 10.0.0.2, down",
        "1, r1-dup, 10.0.0.9, up",
        "x, bad, 10.0.0.3, up",
        "3, r3, 10.0.0.3",
        "  4 , r4 , 10.0.0.4 , up  ",
    };
    static Table t;
    load(&t, lines, 6);

    Entry *e1 = find(&t, 1);
    Entry *e4 = find(&t, 4);
    check(e1 != NULL && strcmp(e1->hostname, "r1") == 0, "duplicate-keeps-first");
    check(t.count == 3, "malformed-skipped");
    check(e4 != NULL && strcmp(e4->status, "up") == 0, "spaces-trimmed");
    check(find(&t, 9) == NULL, "missing-id");
    return 0;
}

// follow-up:
// 1. many lookups -> sort items by id once (qsort), then bsearch: O(log n) per lookup
// 2. ids not small, n large -> hash table: bucket = id % B, chain entries per bucket
// 3. read a real file -> fgets each line into a char buffer, same parse_line
