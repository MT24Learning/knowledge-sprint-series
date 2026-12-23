"""Episode 7 - the numbers on screen, from code you can run.

  pip install numpy==2.4.4
  python3 mt24_lab_episode07_data.py          # prints the numbers and writes mt24_lab_episode07_data.json

1. The leak (Try It of Sprint 20, same seed): 200 families of five near-copies, labels from coin flips.
   Split by row: every test row has a copy in training. Split by family: none has.
2. The same two splits, 1,000 times with other seeds (new for the episode).
3. The table that says no and the seal (Try It of Sprint 21).
4. The six rows that must add up (Try It of Sprint 19).
"""
import csv
import hashlib
import json
import os
import re
import sqlite3

import numpy as np

out = {"numpy": np.__version__, "sqlite": sqlite3.sqlite_version}
G, K = 200, 5                                       # families, copies in each


def world(rng):
    g = np.repeat(np.arange(G), K)
    c = rng.normal(size=(G, 8))
    X = c[g] + 0.05 * rng.normal(size=(G * K, 8))
    return g, X, rng.integers(0, 2, G)[g]           # one coin flip per family: nothing to learn


def score(g, X, y, test):
    """One nearest neighbour: each test row gets the label of the closest training row."""
    tr = ~test
    a, b = X[test], X[tr]
    d = (a ** 2).sum(1)[:, None] + (b ** 2).sum(1)[None] - 2 * a @ b.T
    return y[tr][d.argmin(1)] == y[test], np.isin(g[test], g[tr])


# 1. Seed 20, as printed on the image
rng = np.random.default_rng(20)
g, X, y = world(rng)
by_row = rng.random(G * K) < 0.2
pick = rng.choice(G, 40, replace=False)
by_family = np.isin(g, pick)
for name, test in (("row", by_row), ("family", by_family)):
    hit, seen = score(g, X, y, test)
    state = np.zeros(G * K, int)                    # 0 training, 1 test and right, 2 test and wrong
    state[np.where(test)[0]] = np.where(hit, 1, 2)
    out[name] = dict(n=int(test.sum()), train=int((~test).sum()), score=round(float(hit.mean()), 3),
                     right=int(hit.sum()), seen=round(float(seen.mean()), 3), state="".join(map(str, state)))
    print(name, {k: v for k, v in out[name].items() if k != "state"})
out["labels"] = "".join(map(str, y[::K]))

# 2. A thousand other seeds
R = {"row": [], "family": []}
for seed in range(1000):
    r = np.random.default_rng(1000 + seed)
    g, X, y = world(r)
    R["row"].append(score(g, X, y, r.random(G * K) < 0.2)[0].mean())
    R["family"].append(score(g, X, y, np.isin(g, r.choice(G, 40, replace=False)))[0].mean())
for k, v in R.items():
    v = np.array(v)
    out[k]["reruns"] = dict(n=len(v), mean=round(float(v.mean()), 3), low=round(float(v.min()), 3), high=round(float(v.max()), 3),
                            hist=np.histogram(v, bins=np.arange(0.2, 1.0251, 0.025))[0].tolist())
    print(k, "1,000 reruns:", {a: b for a, b in out[k]["reruns"].items() if a != "hist"})

# 3. A loose table, a strict one, and a seal
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE loose(score REAL)")
db.execute("CREATE TABLE tight(score REAL CHECK(score BETWEEN 0 AND 1)) STRICT")
out["table"] = []
for v in (0.91, "n/a", 1.7):
    for t in ("loose", "tight"):
        try:
            db.execute(f"INSERT INTO {t} VALUES (?)", (v,))
            out["table"].append([t, str(v), "stored"])
        except sqlite3.IntegrityError as e:
            out["table"].append([t, str(v), str(e)])
print(out["table"], db.execute("SELECT typeof(score), COUNT(*) FROM loose GROUP BY 1").fetchall())
data = b"id,gene,score\n1,TP53,0.91\n"
out["seal"] = [hashlib.sha256(data).hexdigest(), hashlib.sha256(data.replace(b"91", b"19")).hexdigest()]
out["seal_same"] = sum(a == b for a, b in zip(*out["seal"]))
print(out["seal"], "characters unchanged:", out["seal_same"], "of 64")

# 4. Six rows in, six accounted for
RAW = "1,TP53,0.91\n2,SEPT2,0.40\n2,SEPT2,0.40\n3,1-Mar,0.77\n4,BRCA1,n/a\n5,EGFR,0.63"
rows, ok, bad = [*csv.reader(RAW.split())], {}, []
for i, gene, s in rows:
    try:
        if re.match(r"\d+-", gene):
            raise ValueError(gene)
        ok[i] = int(i), gene, float(s)
    except ValueError:
        bad.append(i)
out["etl"] = dict(rows=len(rows), loaded=len(ok), merged=len(rows) - len(ok) - len(bad), aside=bad)
print(out["etl"])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mt24_lab_episode07_data.json"), "w"))
