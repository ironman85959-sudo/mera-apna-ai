import numpy as np
from model import *

text = open("data.txt", encoding="utf-8").read()
chars = sorted(set(text))
ix = {c: i for i, c in enumerate(chars)}
pad = "\n" * CTX + text
X = np.array([[ix[c] for c in pad[i:i + CTX]] for i in range(len(text))])
Y = np.array([ix[c] for c in text])

p = init(len(chars))
m = {k: 0 * v for k, v in p.items()}
v = {k: 0 * val for k, val in p.items()}
for t in range(1, 1501):
    e, h, q = forward(p, X)
    n = len(Y)
    loss = -np.log(q[np.arange(n), Y] + 1e-9).mean()
    d = q; d[np.arange(n), Y] -= 1; d /= n
    g = {"W2": h.T @ d, "b2": d.sum(0)}
    dh = (d @ p["W2"].T) * (1 - h * h)
    g["W1"] = e.T @ dh; g["b1"] = dh.sum(0)
    de = (dh @ p["W1"].T).reshape(n, CTX, EMB)
    g["C"] = np.zeros_like(p["C"]); np.add.at(g["C"], X, de)
    for k in p:
        m[k] = 0.9 * m[k] + 0.1 * g[k]
        v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
        p[k] -= 0.01 * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    if t % 300 == 0:
        print(f"step {t} loss {loss:.4f}")

np.savez("weights.npz", chars=np.array(chars), **p)
print("weights.npz save ho gaya")
