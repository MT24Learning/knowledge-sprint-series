"""Episode 10: every number on screen, rerun (Sprints 31-32).   numpy, scikit-learn
One neuron on XOR, two hidden units, the gradient checked twice, three step sizes, a start from zero, and a signal through 12 layers."""
import json

import numpy as np
from sklearn.datasets import make_moons

out = {}
X4 = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
XOR = np.array([0, 1, 1, 0])
# ---- Rosenblatt's rule on XOR: what it knows at the end of every round
w, b, rounds = np.zeros(2), 0.0, []
for e in range(1, 101):
    miss = 0
    for x, t in zip(X4, XOR):
        err = t - int(w @ x + b > 0)
        w = w + err * x
        b += err
        miss += err != 0
    rounds.append([float(w[0]), float(w[1]), float(b), int(miss)])
same = next(k for k in range(100) if all(r[:3] == rounds[k][:3] for r in rounds[k:]))
out["perceptron"] = dict(first_rounds=rounds[:5], repeats_from_round=same + 1, misses_last=rounds[-1][3])
g = np.linspace(-2, 2, 41)
best = max(int(((X4 @ np.array([a, c]) + d > 0).astype(int) == XOR).sum()) for a in g for c in g for d in g)
out["best_line"] = best
H = np.maximum(0, X4 @ np.ones((2, 2)) + np.array([0, -1]))
out["hidden"] = dict(points=H.tolist(), out=(H @ np.array([1, -2])).tolist())
# ---- a small network on two moons
X, y = make_moons(200, noise=.2, random_state=32)
y = y[:, None]
s = lambda z: .5 + .5 * np.tanh(z / 2)
act = {"sig": (s, lambda a: a * (1 - a)), "relu": (lambda z: z * (z > 0), lambda a: a > 0)}
aug = lambda A: np.c_[A, np.ones(len(A))]


def init(S, seed, gain):
    r = np.random.default_rng(seed)
    return [r.normal(0, (gain / m) ** .5, (m + 1, n)) for m, n in zip(S, S[1:])]


def step(W, f="sig"):
    fn, dg = act[f]
    A = [X]
    for w_ in W[:-1]:
        A.append(fn(aug(A[-1]) @ w_))
    z = aug(A[-1]) @ W[-1]
    d, G, D = (s(z) - y) / len(X), [], []
    for l in range(len(W) - 1, -1, -1):
        G[:0], D[:0] = [aug(A[l]).T @ d], [d]
        if l:
            d = d @ W[l][:-1].T * dg(A[l])
    return np.mean(np.logaddexp(0, z) - y * z), G, D, ((z > 0) == y).mean()


def fit(W, lr=1, f="sig", n=2000):
    curve = []
    for _ in range(n):
        L, G, D, acc = step(W, f)
        curve.append(float(L))
        W = [w_ - lr * g_ for w_, g_ in zip(W, G)]
    return curve, float(acc), W


W, V = init([2, 3, 1], 32, 1), init([2, 3, 1], 1, 1)
e = lambda t: step([w_ + t * v for w_, v in zip(W, V)])[0]
out["check"] = dict(backprop="%.10f" % sum((g_ * v).sum() for g_, v in zip(step(W)[1], V)), nudge="%.10f" % ((e(1e-5) - e(-1e-5)) / 2e-5))
keep = sorted({int(round(k)) for k in np.r_[np.arange(0, 40), np.geomspace(40, 1999, 60)]})
out["steps"] = {}
for lr in (.01, 1, 30):
    c, acc, _ = fit(init([2, 16, 1], 1, 2), lr, "relu")
    out["steps"][str(lr)] = dict(start=c[0], end=c[-1], top=max(c), top_at=int(np.argmax(c)), acc=acc, curve=[[k, c[k]] for k in keep])
_, acc, W = fit([np.zeros((3, 16)), np.zeros((17, 1))])
out["zero"] = dict(units=16, distinct=len({*map(tuple, W[0].T.round(9))}), acc=acc)
N = np.linalg.norm
out["depth"] = {}
for f, gain in (("sig", 1), ("relu", 2)):
    D = step(init([2] + [32] * 12 + [1], 32, gain), f)[2]
    out["depth"][f] = [float(N(D[k]) / N(D[11])) for k in range(12)]
json.dump(out, open(__file__.replace(".py", ".json"), "w"))
print({k: v for k, v in out.items() if k not in ("steps", "depth")})
print({k: {q: v[q] for q in v if q != "curve"} for k, v in out["steps"].items()})
print([("%.1e" % v) for v in out["depth"]["sig"]], [round(v, 2) for v in out["depth"]["relu"]])
