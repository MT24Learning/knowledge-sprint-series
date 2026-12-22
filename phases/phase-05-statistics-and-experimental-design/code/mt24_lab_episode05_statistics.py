"""Episode 5 - the numbers on screen, from code you can run.

  pip install numpy==2.4.4 scipy==1.17.1
  python3 mt24_lab_episode05_statistics.py          # prints the numbers and writes mt24_lab_episode05_statistics.json

1. The tea test (new for the episode): 1,000 people who only guess, eight cups each.
2-4. The Try It code of Sprints 13, 14 and 15, same seeds, so the numbers match the published images.
"""
import json
import os
from math import comb

import numpy as np
from scipy.stats import nct, t as tdist, ttest_ind

out = {"numpy": np.__version__}

# 1. Eight cups, four milk-first, random order. A guesser picks any four cups.
rng = np.random.default_rng(5)                      # Episode 5, seed 5
truth = np.array([1, 1, 1, 1, 0, 0, 0, 0])
cups = rng.permuted(np.tile(truth, (1000, 1)), axis=1)    # the order each person is served
guess = rng.permuted(np.tile(truth, (1000, 1)), axis=1)   # the four cups each person names, blindly
right = (cups == guess).sum(1)                      # 0, 2, 4, 6 or 8 cups right
out["tea"] = dict(n=1000, luck="1/%d" % comb(8, 4), p=round(1 / comb(8, 4), 4),
                  perfect=int((right == 8).sum()), right=right.tolist(),
                  counts={int(k): int((right == k).sum()) for k in (0, 2, 4, 6, 8)})

# 2. Sprint 13: one average settles, the other never does.
rng = np.random.default_rng(13)
N = 100_000
e = rng.exponential(1, N)                           # true mean 1
c = rng.standard_cauchy(N)                          # no mean at all
k = np.unique(np.round(np.logspace(0, 5, 420)).astype(int))
run = lambda x: (np.cumsum(x)[k - 1] / k).round(4).tolist()
out["means"] = dict(k=k.tolist(), exponential=run(e), cauchy=run(c))

# 3. Sprint 14: how often a test finds a real, medium effect (d = 0.5).
rng = np.random.default_rng(14)


def power(n, d, reps=10_000):
    a, b = rng.normal(0, 1, (reps, n)), rng.normal(d, 1, (reps, n))
    return float((ttest_ind(b, a, axis=1)[1] < .05).mean())


out["false_alarms_64"] = power(64, 0)
out["power_64"], out["power_20"] = power(64, .5), power(20, .5)

ns = list(range(4, 101, 2))                         # the exact curve behind those two points
crit = [tdist.ppf(.975, 2 * m - 2) for m in ns]
out["curve"] = dict(n=ns, power=[round(float(nct.sf(q, 2 * m - 2, .5 * (m / 2) ** .5)
                                             + nct.cdf(-q, 2 * m - 2, .5 * (m / 2) ** .5)), 4)
                                 for m, q in zip(ns, crit)])

# 4. Sprint 15: the doctor chooses, or the coin does. The true effect is +1.
rng = np.random.default_rng(15)
n = 100_000
z = lambda: rng.normal(size=n)
s = z()                                             # severity
y = lambda t: t - 2 * s + z()
gap = lambda t, o: float(o[t].mean() - o[~t].mean())
t = s + z() > 0                                     # sicker -> treated
out["doctor"] = round(gap(t, y(t)), 3)
r = rng.random(n) < .5
out["coin"] = round(gap(r, y(r)), 3)

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mt24_lab_episode05_statistics.json"), "w"))
print("numpy", out["numpy"])
print("tea: luck", out["tea"]["luck"], "=", out["tea"]["p"], "| perfect:", out["tea"]["perfect"], "of 1000",
      "| expected %.1f" % (1000 / 70), "|", out["tea"]["counts"])
i = [out["means"]["k"].index(min(out["means"]["k"], key=lambda q: abs(q - v))) for v in (10, 1000, 100000)]
print("means:", [(out["means"]["k"][j], out["means"]["exponential"][j], out["means"]["cauchy"][j]) for j in i])
print("cauchy range after 100 draws:", min(v for q, v in zip(out["means"]["k"], out["means"]["cauchy"]) if q > 100),
      max(v for q, v in zip(out["means"]["k"], out["means"]["cauchy"]) if q > 100))
print("power: 64 ->", out["power_64"], "| 20 ->", out["power_20"], "| false alarms:", out["false_alarms_64"])
print("exact power: 20 ->", out["curve"]["power"][ns.index(20)], "| 64 ->", out["curve"]["power"][ns.index(64)])
print("doctor chooses:", out["doctor"], "| coin flip:", out["coin"])
