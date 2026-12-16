# Multi-head causal self-attention in numpy, plus one decode step with a KV cache.
# Low-probability insurance: this JD says no model kernels, but some ByteDance teams
# ask for a simple attention by hand. x is (T, D); wq, wk, wv, wo are (D, D); D is a
# multiple of heads. Token p may attend to positions <= p. Check: decoding tokens one
# by one with a KV cache gives the same output as the full causal pass.
# core idea: softmax(Q K^T / sqrt(d)) V per head, with a causal mask; cache K and V.

import numpy as np


def softmax(x):
    # subtract the row max so exp never overflows
    x = x - x.max(axis=-1, keepdims=True)
    e = np.exp(x)
    return e / e.sum(axis=-1, keepdims=True)


# (T, D) -> (heads, T, D / heads)
def split_heads(x, heads):
    t = x.shape[0]
    d = x.shape[1]
    return x.reshape(t, heads, d // heads).transpose(1, 0, 2)


# (heads, T, dh) -> (T, heads * dh)
def merge_heads(x):
    t = x.shape[1]
    return x.transpose(1, 0, 2).reshape(t, -1)


# Full pass over the whole sequence. T: O(T^2 D + T D^2), S: O(heads T^2).
def attention(x, wq, wk, wv, wo, heads):
    q = split_heads(x @ wq, heads)
    k = split_heads(x @ wk, heads)
    v = split_heads(x @ wv, heads)
    t = x.shape[0]
    dh = q.shape[-1]
    # scores[h, p, s] = how much position p looks at position s in head h
    scores = q @ k.transpose(0, 2, 1) / np.sqrt(dh)
    future = np.triu(np.ones((t, t), dtype=bool), k=1)
    scores = np.where(future, -np.inf, scores)
    return merge_heads(softmax(scores) @ v) @ wo


# One new token (1, D): append its K, V to the cache, attend over everything cached.
# No mask needed: the cache only holds the past and the token itself. T: O(T D + D^2).
def decode_step(x_new, cache, wq, wk, wv, wo, heads):
    q = split_heads(x_new @ wq, heads)
    cache["k"] = np.concatenate([cache["k"], split_heads(x_new @ wk, heads)], axis=1)
    cache["v"] = np.concatenate([cache["v"], split_heads(x_new @ wv, heads)], axis=1)
    dh = q.shape[-1]
    scores = q @ cache["k"].transpose(0, 2, 1) / np.sqrt(dh)
    return merge_heads(softmax(scores) @ cache["v"]) @ wo


def test(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    rng = np.random.default_rng(0)
    t = 4
    d = 8
    heads = 2
    x = rng.standard_normal((t, d))
    wq = rng.standard_normal((d, d))
    wk = rng.standard_normal((d, d))
    wv = rng.standard_normal((d, d))
    wo = rng.standard_normal((d, d))

    full = attention(x, wq, wk, wv, wo, heads)
    cache = {"k": np.zeros((heads, 0, d // heads)), "v": np.zeros((heads, 0, d // heads))}
    rows = []
    for pos in range(t):
        rows.append(decode_step(x[pos:pos + 1], cache, wq, wk, wv, wo, heads))
    test("cache-matches-full", np.allclose(full, np.concatenate(rows, axis=0)))
    test("softmax-stable", np.allclose(softmax(np.array([1000.0, 1000.0])), [0.5, 0.5]))


main()


# ==================== follow-up 3 ====================
# Same inputs as attention(), plus a positive tile size. No full T x T matrix.
# Process one query and head at a time for clarity, without a fused GPU kernel.


# core idea: when the running maximum grows, rescale both sums to the new maximum.
# T: O(T^2 D + T D^2), S: O(T D + tile + D) auxiliary
def attention_tiled(x, wq, wk, wv, wo, heads, tile):
    if tile <= 0:
        raise ValueError("expected a positive tile size")
    q = split_heads(x @ wq, heads)
    k = split_heads(x @ wk, heads)
    v = split_heads(x @ wv, heads)
    dh = q.shape[-1]
    out = np.empty_like(q, dtype=np.float64)
    for h in range(heads):
        for pos in range(len(x)):
            peak = -np.inf
            total = 0.0
            acc = np.zeros(dh)
            for left in range(0, pos + 1, tile):
                right = min(left + tile, pos + 1)
                scores = k[h, left:right] @ q[h, pos] / np.sqrt(dh)
                new_peak = max(peak, scores.max())
                scale = np.exp(peak - new_peak)
                weights = np.exp(scores - new_peak)
                acc = acc * scale + weights @ v[h, left:right]
                total = total * scale + weights.sum()
                peak = new_peak
            out[h, pos] = acc / total
    return merge_heads(out) @ wo

# follow-up:
# 1. GQA -> fewer K / V heads; np.repeat each K / V head over its group of Q heads
# 2. batch of sequences with padding -> add a padding mask next to the causal mask
