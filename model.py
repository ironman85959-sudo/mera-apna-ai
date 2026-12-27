"""Chhota character-level neural network (sirf numpy)."""
import numpy as np

CTX, EMB, HID = 16, 16, 128

def init(vocab, seed=1):
    r = np.random.default_rng(seed)
    return {"C": r.normal(0, 1, (vocab, EMB)),
            "W1": r.normal(0, 0.1, (CTX * EMB, HID)), "b1": np.zeros(HID),
            "W2": r.normal(0, 0.1, (HID, vocab)), "b2": np.zeros(vocab)}

def forward(p, X):
    e = p["C"][X].reshape(len(X), -1)
    h = np.tanh(e @ p["W1"] + p["b1"])
    z = h @ p["W2"] + p["b2"]
    z -= z.max(1, keepdims=True)
    q = np.exp(z)
    return e, h, q / q.sum(1, keepdims=True)
