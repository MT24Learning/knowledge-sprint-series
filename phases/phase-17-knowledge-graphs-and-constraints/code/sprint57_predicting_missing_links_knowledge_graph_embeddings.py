import numpy as np, pandas as pd
from collections import defaultdict

def load(folder):                                # each fact twice: (h, r, t), (t, r + m, h)
    skip, order = (1, [0, 2, 1]) if folder == "WN18" else (0, [0, 1, 2])
    parts = [pd.read_csv(f"{folder}/{p}.txt", sep=r"\s+", header=None, skiprows=skip,
             dtype=str)[order].set_axis([0, 1, 2], axis=1) for p in ("train", "valid", "test")]
    raw = pd.concat(parts)
    ent, names = pd.factorize(pd.concat([raw[0], raw[2]]))
    rel, kinds = pd.factorize(raw[1])
    ids = np.c_[ent[:len(raw)], rel, ent[len(raw):]]
    cuts = np.cumsum([len(p) for p in parts[:-1]])
    return ([np.vstack([a, a[:, ::-1] + (0, len(kinds), 0)]) for a in np.split(ids, cuts)],
            len(names), 2 * len(kinds))

def twin_rule(train, m):                         # c implies r if 90% of c's pairs are r's
    pairs = [set(map(tuple, train[train[:, 1] == r][:, ::2].tolist())) for r in range(m)]
    return [set().union(*(pairs[c] for c in range(m) if c != r and
            len(pairs[c] & pairs[r]) >= .9 * len(pairs[c]))) for r in range(m)]

def embed(train, n, m, d=50):                    # ComplEx: score = Re(h * r * conj(t))
    rng = np.random.default_rng(57)
    E, R = (rng.normal(0, .1, (k, 2 * d)).astype("f4").view("c8") for k in (n, m))
    past = {id(W): np.full(W.shape, 1e-8, "f4") for W in (E, R)}
    for epoch in range(10):
        for batch in np.array_split(rng.permutation(len(train)), len(train) // 1000):
            h, r, t = train[batch].T
            x = rng.integers(n, size=1000)       # the true tail against 1000 random ones
            q = E[h] * R[r]
            p = np.c_[(q * E[t].conj()).sum(1), q @ E[x].conj().T].real
            p = np.exp(p - p.max(1, keepdims=True))
            p /= p.sum(1, keepdims=True)         # softmax, then the gradient of its loss
            p[:, 0] -= 1
            g = p[:, :1] * E[t] + p[:, 1:] @ E[x]
            up = np.vstack([g * R[r].conj(), p[:, :1] * q, p[:, 1:].T @ q])
            for W, i, grad in (E, np.r_[h, t, x], up), (R, r, g * E[h].conj()):
                row, at = np.unique(i, return_inverse=True)
                step = np.zeros((len(row), d), "c8")
                np.add.at(step, at, grad)
                past[id(W)][row] += abs(step) ** 2     # Adagrad
                W[row] -= .1 * step / np.sqrt(past[id(W)][row])
    return lambda q: ((E[q[:, 0]] * R[q[:, 1]]) @ E.conj().T).real

for name in ("WN18", "WN18RR"):
    (train, valid, test), n, m = load(name)
    known, twins, score = defaultdict(set), twin_rule(train, m), embed(train, n, m)
    for h, r, t in np.vstack([train, valid, test]).tolist():
        known[h, r].add(t)
    rank, twin = [], np.array([(h, t) in twins[r] for h, r, t in test.tolist()])
    for q in np.array_split(test, 40):
        for s, (h, r, t) in zip(score(q), q.tolist()):
            right = s[t]
            s[list(known[h, r])] = -np.inf       # other true answers do not count
            rank.append(1 + (s > right).sum())
    first = np.array(rank) == 1                  # is the top-scored answer the true one?
    print(f"{name}: {len(test) // 2} test facts, {twin.mean():.1%} with a twin in train")
    print(f"  ComplEx, first answer right: {first.mean():.0%} | with a twin"
          f" {first[twin].mean():.0%} | without {first[~twin].mean():.0%}")

# Output (Python 3.13.18, numpy 2.5.3, pandas 3.0.5):
# WN18: 5000 test facts, 93.2% with a twin in train
#   ComplEx, first answer right: 93% | with a twin 99% | without 13%
# WN18RR: 3134 test facts, 33.6% with a twin in train
#   ComplEx, first answer right: 37% | with a twin 99% | without 5%
