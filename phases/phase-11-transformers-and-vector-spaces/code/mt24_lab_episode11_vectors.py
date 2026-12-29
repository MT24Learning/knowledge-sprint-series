"""Episode 11: every computed number on screen, rerun (Sprints 33-35).   numpy, scipy
Angles between words, king - man + woman, the neighbours of "hot", the word "bank" in two sentences, order, and where the weights live.
Data: glove-wiki-gigaword-50 (PDDL licence), read from ~/gensim-data, where sprint33 downloads it; or set MT24_DATA to its folder."""
import gzip
import json
import os

import numpy as np
from scipy.special import softmax

DATA = os.environ.get("MT24_DATA") or os.path.expanduser("~/gensim-data/glove-wiki-gigaword-50")
w, v = [], []
with gzip.open(os.path.join(DATA, "glove-wiki-gigaword-50.gz"), "rt", encoding="utf-8") as f:
    f.readline()
    for ln in f:
        p = ln.rstrip().split(" ")
        w.append(p[0])
        v.append(np.array(p[1:], dtype=np.float32))
V = np.stack(v)
ix = {k: i for i, k in enumerate(w)}
E = V / np.linalg.norm(V, axis=1)[:, None]
u = lambda t: E[ix[t]]                                    # noqa: E731
out = {"angles": {t: round(float(np.degrees(np.arccos(u("cat") @ u(t)))), 1) for t in ("dog", "kitten", "car", "democracy")}}
q = u("king") - u("man") + u("woman")
s = E @ q / np.linalg.norm(q)
out["king"] = [[w[i], round(float(s[i]), 3)] for i in np.argsort(-s)[:4]]
out["hot"] = [w[i] for i in np.argsort(-(E @ u("hot")))[1:7]]


def rank(vec, t):
    s_ = E @ (vec / np.linalg.norm(vec))
    return int((s_ > s_[ix[t]]).sum())


out["bank_alone"] = {t: rank(V[ix["bank"]], t) for t in ("river", "loan")}
out["bank"] = {}
for tag, sent in (("river", "we sat on the river bank"), ("loan", "she took a loan from the bank")):
    X = V[[ix[t] for t in sent.split()]]
    W = softmax(X @ X.T / np.sqrt(X.shape[1]), axis=-1)
    b = sent.split().index("bank")
    Y = W @ X
    out["bank"][tag] = dict(words=sent.split(), weights=[round(float(z), 3) for z in W[b]], river=rank(Y[b], "river"), loan=rank(Y[b], "loan"))
# one layer: does it see the order of its tokens? (sprint35, seed 35)
rng = np.random.default_rng(35)
n, d, h, dff = 5, 16, 4, 64
P = lambda a, b: rng.normal(0, a ** -0.5, (a, b))         # noqa: E731
Wq, Wk, Wv, Wo = (P(d, d) for _ in range(4))
W1, W2 = P(d, dff), P(dff, d)
norm = lambda x: (x - x.mean(-1, keepdims=True)) / x.std(-1, keepdims=True)      # noqa: E731


def block(x):
    y = norm(x)
    q_, k_, v_ = (np.stack(np.split(y @ m, h, 1)) for m in (Wq, Wk, Wv))
    A = softmax(q_ @ k_.transpose(0, 2, 1) / np.sqrt(d // h), axis=-1) @ v_
    x = x + np.concatenate(A, 1) @ Wo
    return x + np.maximum(0, norm(x) @ W1) @ W2


fr = 1e4 ** (np.arange(0, d, 2) / d)
a = np.arange(n)[:, None] / fr
pe = np.dstack([np.sin(a), np.cos(a)]).reshape(n, d)
x, p = rng.normal(size=(n, d)), [3, 0, 4, 1, 2]
gap = lambda a, b: round(float(np.abs(a - b).max()), 2)   # noqa: E731
out["shuffle"] = dict(plain=gap(block(x)[p], block(x[p])), positions=gap(block(x + pe)[p], block(x[p] + pe)))
D, F = 512, 2048
att, ffn = 4 * D * D + 4 * D, 2 * D * F + F + D
out["layer"] = dict(attention=att, ffn=ffn, share=round(ffn / (att + ffn + 4 * D), 2))
# a map of the sky: real words, two directions of their own vectors
groups = {"animals": "cat dog kitten puppy horse cow lion tiger rabbit mouse", "money": "loan credit deposit mortgage cash lender savings debt",
          "water": "river lake shore valley creek stream delta canal", "royals": "king queen prince princess throne crown",
          "food": "bread cheese soup rice cake sugar salt butter", "kitchen": "hot cold warm cool dry"}
names = [t for g in groups.values() for t in g.split()]
M = np.stack([u(t) for t in names])
M = M - M.mean(0)
U, S, _ = np.linalg.svd(M, full_matrices=False)
XY = U[:, :2] * S[:2]
XY = XY / np.abs(XY).max(0)
out["sky"] = {t: [round(float(XY[i, 0]), 3), round(float(XY[i, 1]), 3)] for i, t in enumerate(names)}
out["groups"] = {k: g.split() for k, g in groups.items()}
json.dump(out, open(__file__.replace(".py", ".json"), "w"), indent=1)
print(json.dumps({k: v_ for k, v_ in out.items() if k not in ("sky", "groups")}, indent=1))
