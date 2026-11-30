def in_others(arr, skip, sub):
    for i in range(len(arr)):
        if i != skip and sub in arr[idx]:
            return True
    return False

def shorest_substrings(arr):
    out = []
    for i in range(len(arr)):
        s = arr[i]
        best = ""
        for sz in range(1, len(s) + 1):
            for start in range(len(s) - sz + 1):
                sub = s[start : start + sz]
                if in_others(arr, i, sub):
                    continue
                if best == "" or sub < best:
                    best = sub
            if best != "":  # find one at cur len
                break
        out.append(best)
    return out

def underline_one(lower, idx, original):
    n = len(original)
    for size in range(1, n + 1):
        for start in range(n - size + 1):
            end = start + size
            if in_others(lower, idx, lower[idx][start : end]):
                continue
            before = original[:start]
            middle = original[start:end]
            after = original[end:]
            return before + "<u>" + middle + "</u>" + after
    return original

def underline_unique(arr):
    lower = [s.lower() for s in arr]
    out = []
    for i in range(len(arr)):
        out.append(underline_one(lower, idx, arr[idx]))
    return out
