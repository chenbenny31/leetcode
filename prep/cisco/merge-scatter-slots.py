"""
merge sorted incoming valus into a list of sorted vals and empty slots in place

"""

# pack the liva vals to the front, fill from back to avoid overwrite
# T: O(m + n), S: O(1)
def merge_scattered(vals, incoming):
    pack = 0
    for val in vals:
        if val is not None:
            vals[pack] = val
            pack += 1
    left = pack - 1
    right = len(incoming) - 1
    write = len(vals) - 1
    while right >= 0:
        if left >= 0 and vals[left] > incoming[right]:
            vals[write] = vals[left]
            left -= 1
        else:
            vals[write] = incoming[right]
            right -= 1
        write -= 1
