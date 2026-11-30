from collections import Counter

def proportion(s):
    cnt = Counter(s)
    top = max(cnt.values())
    total = 0
    for f in cnt.values():
        if f == top:
            total += f
    return total / len(s)

def drop_shared(words, keep_idx):
    inwords = Counter()
    for w in words:
        for c in set(w):
            inwords[c] += 1
    out = ""
    for i in keep_idx:
        for c in word[i]:
            if inwords[c] == 1:
                out += c
    return out

def lowest_idxs(words):
    prop = [proportion(w) for w in words]
    lowets = min(prop)
    return [idx for idx in range(len(words)) if prop[idx] == lowest]

def lowets_proportion(words):
    return droop_shared(words, lowest_idxs(words))

def sim(a, b):
    cnt_a = Counter(a)
    cnt_b = Counter(b)
    share = 0
    total = 0
    for c in set(a) | set(b):
        share += min(cnt_a[c], cnt_b[c])
        total += max(cnt_a[c], cnt_b[c])
    if total == 0:
        return 0.0
    return share / total

def lowest_proportion_by_sim(words):
    cand = lowest_idxs(words)
    k = len(cand)
    if k == 1:
        return drop_shared(words, cand)
    score = [1.0] * k
    for a in range(k):
        for b in range(k):
            if a == b:
                continue
            score[a] = min(score[a], sim(words[cand[a]], words[cand[b]]))
    lowets = min(score)
    keep = [cand[a] for a in range(k) if score[a] == lowest]
    return drop_shared(words, keep)
                       
