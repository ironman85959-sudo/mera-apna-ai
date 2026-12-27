import numpy as np
from model import *

d = np.load("weights.npz")
chars = list(d["chars"])
ix = {c: i for i, c in enumerate(chars)}
p = {k: d[k] for k in ("C", "W1", "b1", "W2", "b2")}

def reply(msg):
    s = "\n" * CTX + "Q: " + msg.lower().strip() + "\nA: "
    out = ""
    for _ in range(60):
        x = np.array([[ix.get(c, ix[" "]) for c in s[-CTX:]]])
        c = chars[int(forward(p, x)[2][0].argmax())]
        if c == "\n":
            break
        s += c; out += c
    return out

if __name__ == "__main__":
    print("Band karne ke liye 'exit' likho")
    while (m := input("Tum: ")) != "exit":
        print("AI:", reply(m))
