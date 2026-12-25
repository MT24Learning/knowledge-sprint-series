"""Episode 9: every number on screen, rerun (Sprints 26-30).   numpy, scikit-learn, scipy
Iris contest, the digit nine, three borders on two wine measurements, ridge with 5 folds, and the best of a million coin flips."""
import json

import numpy as np
from scipy.stats import binom
from sklearn.datasets import load_diabetes, load_digits, load_iris, load_wine
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import KFold, cross_validate, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeClassifier

out = {}
# ---- the flower contest: versicolor (0) or virginica (1) from petal length and width; 70 learned, 30 new (Sprint 26)
X, y = load_iris(return_X_y=True)
X, y = X[y > 0][:, 2:], y[y > 0] - 1
i = np.random.default_rng(26).permutation(100)
tr, te = i[:70], i[70:]
best = None
for f in (0, 1):
    for c in np.unique(X[tr][:, f]):
        e = (((X[tr][:, f] > c) != y[tr]).sum(), f, float(c))
        if best is None or e[0] < best[0]:
            best = e
book = {}
for a, b in zip(X[tr], y[tr]):
    book.setdefault(tuple(a), []).append(int(b))
book = {k: max(set(v), key=v.count) for k, v in book.items()}
look = [book.get(tuple(a), -1) for a in X[te]]
floor = int(np.bincount(y[tr]).argmax())
cut = (X[te][:, best[1]] > best[2]).astype(int)
out["iris"] = dict(train=[[float(a), float(b), int(c)] for (a, b), c in zip(X[tr], y[tr])],
                   test=[[float(a), float(b), int(c), int(l), int(k)] for (a, b), c, l, k in zip(X[te], y[te], look, cut)],
                   cut=best[2], feature=best[1], train_errors=int(best[0]),
                   memory_train_errors=int(sum(book[tuple(a)] != b for a, b in zip(X[tr], y[tr]))),
                   answered=int(sum(q >= 0 for q in look)), memory_right=int(sum(q == b for q, b in zip(look, y[te]))),
                   floor_right=int((y[te] == floor).sum()), cut_right=int((cut == y[te]).sum()))
# ---- is it a 9? (Sprint 27)
D, d = load_digits(return_X_y=True)
d9 = (d == 9).astype(int)
A, B, a9, b9 = train_test_split(D, d9, test_size=0.3, random_state=27, stratify=d9)
no = np.zeros_like(b9)
lg = LogisticRegression(max_iter=5000).fit(A, a9).predict(B)
out["nine"] = dict(images=int(len(b9)), nines=int(b9.sum()), always_no=float((no == b9).mean()), balanced=float(balanced_accuracy_score(b9, no)),
                   logistic=float((lg == b9).mean()), logistic_found=int(((lg == 1) & (b9 == 1)).sum()))
# ---- three borders on proline and flavanoids (Sprint 28)
W = load_wine()
cols = [6, 12]                                           # flavanoids, proline
Xw, yw = W.data[:, cols], W.target
wa, wb, ya, yb = train_test_split(Xw, yw, test_size=0.3, random_state=28, stratify=yw)
models = dict(line=make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)), box=DecisionTreeClassifier(max_depth=3, random_state=0),
              near=make_pipeline(StandardScaler(), KNeighborsClassifier(5)), raw=KNeighborsClassifier(5))
gx, gy = np.linspace(250, 1700, 58), np.linspace(0.2, 5.2, 50)
G = np.array([[b, a] for b in gy for a in gx])           # maps are drawn with proline across, flavanoids up
out["wine"] = dict(gx=len(gx), gy=len(gy), learn=int(len(ya)), test=[[float(p), float(f), int(c)] for (f, p), c in zip(wb, yb)])
for k, m in models.items():
    m.fit(wa, ya)
    out["wine"][k] = dict(right=int((m.predict(wb) == yb).sum()), of=int(len(yb)), map="".join(map(str, m.predict(G))))
# ---- too free, too tight (Sprint 29)
Xd, yd = load_diabetes(return_X_y=True)
da, db, za, zb = train_test_split(Xd, yd, test_size=0.3, random_state=29)
rows = []
for a in 10 ** (np.arange(-6, 9) / 2.0):
    p = make_pipeline(PolynomialFeatures(2, include_bias=False), StandardScaler(), Ridge(alpha=a))
    r = cross_validate(p, da, za, cv=KFold(5, shuffle=True, random_state=29), scoring="neg_mean_squared_error", return_train_score=True)
    rows.append([float(a), float(-r["train_score"].mean()), float(-r["test_score"].mean())])
out["ridge"] = dict(rows=rows, learn=int(len(za)), sealed=int(len(zb)))
# ---- the best of a million coin flips on 70 labels: its median score (Sprint 30)
H = 10 ** 6
n = np.arange(71)
cdf = 1 - binom.sf(n, 70, 0.5) ** H                      # P(best error count <= n)
e = int(np.searchsorted(cdf, 0.5))
out["luck"] = dict(rules=H, labels=70, errors=e, right=(70 - e) / 70)
best_of = []
for h in (1, 100, 10 ** 4, 10 ** 6):
    e_h = int(np.searchsorted(1 - binom.sf(n, 70, 0.5) ** h, 0.5))
    best_of.append([h, e_h, (70 - e_h) / 70])
out["luck"]["best_of"] = best_of
pick = [int(k) for k in np.r_[np.where(b9 == 0)[0][:7], np.where(b9 == 1)[0][:2]]]            # nine real pictures for the board
pick = [pick[k] for k in (0, 1, 7, 2, 3, 4, 8, 5, 6)]
out["nine"]["pictures"] = [[int(b9[k])] + [int(v) for v in B[k]] for k in pick]
json.dump(out, open(__file__.replace(".py", ".json"), "w"))
print({k: v for k, v in out["iris"].items() if k not in ("train", "test")})
print(out["nine"], {k: out["wine"][k]["right"] for k in models}, len(yb))
print([[round(q, 3) for q in r] for r in rows], out["ridge"]["learn"], out["ridge"]["sealed"])
print(out["luck"])
