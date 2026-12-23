# problem:
# LC 174 Dungeon Game (Hard)
# moving right or down from the top-left to the bottom-right of a grid whose cells add
# or remove health, return the min starting health that stays >= 1

# clarify:
# health -> at least 1 everywhere, start and end cells included
# nothing on the way hurts -> 1
# empty grid -> not expected (LC: m, n >= 1)
# moves -> right or down only

# design:
# backward DP
# from the end backwards, the health needed on entering each cell


# T: O(m*n), S: O(n)
def calculate_minimum_hp(dungeon):
    n = len(dungeon[0])
    need = [float("inf")] * (n + 1)
    need[n - 1] = 1
    for row in reversed(dungeon):
        for j in range(n - 1, -1, -1):
            need[j] = max(1, min(need[j], need[j + 1]) - row[j])
    return need[0]


def test(label, dungeon, want):
    got = calculate_minimum_hp(dungeon)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("trap", [[-3]], 4)
    test("heal", [[5]], 1)
    test("two-by-two", [[1, -3], [-2, 5]], 2)
    test("corridor", [[-2, -3, 3]], 6)


main()


# follow-up:
# 1. one shield -> add a shield-available state to each cell
# 2. recover path -> store the cheaper successor
