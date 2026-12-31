# problem:
# LC 2115 Find All Possible Recipes from Given Supplies
# Return recipes that can be made from supplies and other completed recipes

# clarify:
# supplies -> unlimited, cycles alone cannot start production

# design:
# decrement missing ingredient counts as new names become available


from collections import defaultdict, deque


# T: O(V+E), S: O(V+E)
def find_all_recipes(recipes, ingredients, supplies):
    graph = defaultdict(list)
    need = {}
    queue = deque(supplies)
    for recipe, parts in zip(recipes, ingredients):
        need[recipe] = len(parts)
        for part in parts:
            graph[part].append(recipe)
        if not parts:
            queue.append(recipe)
    res = []
    while queue:
        cur = queue.popleft()
        if cur in need:
            res.append(cur)
        for recipe in graph[cur]:
            need[recipe] -= 1
            if need[recipe] == 0:
                queue.append(recipe)
    return res


def test(label, recipes, ingredients, supplies, want):
    ok = find_all_recipes(recipes, ingredients, supplies) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    recipes = ['a', 'b']
    test("dependency", recipes, [['x'], ['a']], ['x'], recipes)
    test("cycle", recipes, [['b'], ['a']], [], [])
    test("no-ingredients", ["a"], [[]], [], ["a"])


main()


# follow-up:
# 1. unavailable recipes -> report unresolved ingredients
# 2. related problem -> graphs/must/course-schedule.py
