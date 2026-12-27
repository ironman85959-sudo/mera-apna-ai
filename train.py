import numpy as np
from model import *

text = open("data.txt", encoding="utf-8").read()
chars = sorted(set(text))
ix = {c: i for i, c in enumerate(chars)}
X, Y = [], []
for ex in text.strip().split("\nQ: "):
    ex = "Q: " + ex.removeprefix("Q: ").strip() + "\n"
    pad = "\n" * CTX + ex
    for i, c in enumerate(ex):
        X.append([ix[x] for x in pad[i:i + CTX]])
        Y.append(ix[c])
X, Y = np.array(X), np.array(Y)

p = init(len(chars))
m = {k: 0 * v for k, v in p.items()}
v = {k: 0 * val for k, val in p.items()}
rng = np.random.default_rng(0)
N, STEPS = 128, 12000
for t in range(1, STEPS + 1):
    b = rng.integers(0, len(Y), N)
    e, h, q = forward(p, X[b])
    n = N
    loss = -np.log(q[np.arange(n), Y[b]] + 1e-9).mean()
    d = q; d[np.arange(n), Y[b]] -= 1; d /= n
    g = {"W2": h.T @ d, "b2": d.sum(0)}
    dh = (d @ p["W2"].T) * (1 - h * h)
    g["W1"] = e.T @ dh; g["b1"] = dh.sum(0)
    de = (dh @ p["W1"].T).reshape(n, CTX, EMB)
    g["C"] = np.zeros_like(p["C"]); np.add.at(g["C"], X[b], de)
    for k in p:
        m[k] = 0.9 * m[k] + 0.1 * g[k]
        v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
        p[k] -= (0.003 if t < 9000 else 0.0005) * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    if t % 1000 == 0:
        print(f"step {t} loss {loss:.4f}")

np.savez("weights.npz", chars=np.array(chars), **p)
print("weights.npz save ho gaya")
