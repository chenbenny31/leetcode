import math

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def matmul(a, b):
    bt = list(zip(*b))
    return [[dot(row, col) for col in bt] for row in a]

def softmax(scores):
    peak = max(scores)
    weights = [math.exp(x - peak) for x in scores]
    total = sum(weights)
    return [w / total for w in weights]

def single_head(q, k, v):
    t = len(q)
    d = len(q[0])
    out = []

    for i in range(t):
        # QK + scale + causal mask
        scores = []
        for j in range(i + 1):
            scores.append(dot(q[i], k[j]) / math.sqrt(d))

        # normalize
        weights = softmax(scores)

        # weighted sum of V
        row = [0.0] * d
        for j in range(i + 1):
            for c in range(d):
                row[c] += weights[j] * v[j][c]

        out.append(row)
    return out

def attention(x, wq, wk, wv, wo, heads):
    q = matmul(x, wq)
    k = matmul(x, wk)
    v = matmul(x, wv)

    t = len(x)
    d = len(x[0]) // heads

    out = [[] for _ in range(t)]

    for h in range(heads):
        left = h * d
        right = left + d

        qh = [row[left:right] for row in q]
        kh = [row[left:right] for row in k]
        vh = [row[left:right] for row in v]

        head_out = single_head(qh, kh, vh)

        for i in range(t):
            out[i].extend(head_out[i])

    return matmul(out, wo)



