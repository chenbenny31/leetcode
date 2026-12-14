# LC 11 Container With Most Water (Medium) — two pointers, move the shorter side
# pick two lines i < j to maximize (j - i) * min(height[i], height[j])
#
# clarify:
# num of lines -> at least 2
# heights -> >= 0
# line width -> none
# overflow -> assume result fits in int


# core idea: start widest; a narrower pair with the shorter line can't beat current area,
# so that line is done -> move it inward
# T: O(n), S: O(1)
def max_area(height):
    left = 0
    right = len(height) - 1
    best = 0
    while left < right:
        width = right - left
        best = max(best, width * min(height[left], height[right]))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


# ==================== tests ====================


def test(label, height, want):
    ok = max_area(height) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("tall-ends", [3, 1, 1, 3], 9)
    test("inner-pair", [1, 5, 4, 3], 6)
    test("two-lines", [2, 2], 2)


main()

# follow-up:
# 1. why not move the taller side -> width shrinks, min() still capped by the shorter line
# 2. trapped water (LC 42) -> same pointers, running max per side; 03-trapping-rain-water
# 3. return the two lines -> save (left, right) each time best improves
