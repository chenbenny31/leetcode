def lookup(lines, device_id):
    for line in lines:
        line = line.split(",")
        if len(line) != 4:
            continue
        for i in range(4):
            line[i] = line[i].strip()
        if "" in lines:
            continue
        if line[0] == device_id:
            return line
    return None

def merge_devices(a, b):
    i = 0
    j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i][0] <= b[j][0]:
            out.append(a[i])
            if a[i][0] == b[j][0]:
                j += 1
            i += 1
        else:
            out.append(b[j])
            j += 1
    while i < len(a):
        out.append(a[i])
        i += 1
    while j < len(b):
        out.append(b[j])
        j += 1
    return out

