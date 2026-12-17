# 09 · Multi-Head Causal Attention (ByteDance practice) — NumPy and KV caching
# Compute a causal pass and then decode one token at a time with cached keys and
# values. Both methods should give the same output.
#
# clarify:
# shapes -> x is (T, D), weights are (D, D), heads divide D
# mask -> position p may attend to positions 0 through p
# cache -> starts empty, grows by one key and value per head on each step

import numpy as np


def softmax(x):
    # subtract the row max so exp never overflows
    x = x - x.max(axis=-1, keepdims=True)
    weights = np.exp(x)
    return weights / weights.sum(axis=-1, keepdims=True)


# (T, D) -> (heads, T, D / heads)
def split_heads(x, heads):
    t = x.shape[0]
    d = x.shape[1]
    return x.reshape(t, heads, d // heads).transpose(1, 0, 2)


# (heads, T, head_dim) -> (T, heads * head_dim)
def merge_heads(x):
    t = x.shape[1]
    return x.transpose(1, 0, 2).reshape(t, -1)


# T: O(T^2 D + T D^2), S: O(T D + heads T^2)
# core idea: mask future scores before normalizing each row.
def attention(x, wq, wk, wv, wo, heads):
    q = split_heads(x @ wq, heads)
    k = split_heads(x @ wk, heads)
    v = split_heads(x @ wv, heads)
    t = x.shape[0]
    head_dim = q.shape[-1]
    # scores[h, p, s] = how much position p looks at position s in head h
    scores = q @ k.transpose(0, 2, 1) / np.sqrt(head_dim)
    future = np.triu(np.ones((t, t), dtype=bool), k=1)
    scores = np.where(future, -np.inf, scores)
    weights = softmax(scores)
    return merge_heads(weights @ v) @ wo


# One new token (1, D): append its K, V to the cache, attend over everything cached.
# Only past and current tokens are cached, so no mask is needed.
# T: O(T D + D^2), S: O(T D)  # per token, including the cache
# core idea: append the new key and value, then attend over the cache.
def decode_step(x_new, cache, wq, wk, wv, wo, heads):
    q = split_heads(x_new @ wq, heads)
    new_k = split_heads(x_new @ wk, heads)
    new_v = split_heads(x_new @ wv, heads)
    cache["k"] = np.concatenate([cache["k"], new_k], axis=1)
    cache["v"] = np.concatenate([cache["v"], new_v], axis=1)
    head_dim = q.shape[-1]
    scores = q @ cache["k"].transpose(0, 2, 1) / np.sqrt(head_dim)
    weights = softmax(scores)
    return merge_heads(weights @ cache["v"]) @ wo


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


def tiled_row(q, k, v, tile):
    head_dim = len(q)
    peak = -np.inf
    weight_sum = 0.0
    weighted_sum = np.zeros(head_dim)
    for left in range(0, len(k), tile):
        right = min(left + tile, len(k))
        scores = k[left:right] @ q / np.sqrt(head_dim)

        # Put the previous sum and this tile on the same exponential scale.
        new_peak = max(peak, scores.max())
        scale = np.exp(peak - new_peak)
        weights = np.exp(scores - new_peak)
        weighted_sum = weighted_sum * scale + weights @ v[left:right]
        weight_sum = weight_sum * scale + weights.sum()
        peak = new_peak
    return weighted_sum / weight_sum


# T: O(T^2 D + T D^2), S: O(T D)
# core idea: when the running maximum grows, rescale both sums to the new maximum.
def attention_tiled(x, wq, wk, wv, wo, heads, tile):
    if tile <= 0:
        raise ValueError("expected a positive tile size")
    q = split_heads(x @ wq, heads)
    k = split_heads(x @ wk, heads)
    v = split_heads(x @ wv, heads)
    out = np.empty_like(q, dtype=np.float64)
    for h in range(heads):
        for pos in range(len(x)):
            end = pos + 1
            out[h, pos] = tiled_row(q[h, pos], k[h, :end], v[h, :end], tile)
    return merge_heads(out) @ wo

# follow-up:
# 1. GQA -> fewer K / V heads; np.repeat each K / V head over its group of Q heads
# 2. batch of sequences with padding -> add a padding mask next to the causal mask
