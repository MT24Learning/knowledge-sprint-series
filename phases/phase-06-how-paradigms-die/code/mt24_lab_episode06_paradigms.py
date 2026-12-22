"""Episode 6 - the computed numbers on screen, from code you can run.

  pip install numpy==2.4.4 scipy==1.17.1
  python3 mt24_lab_episode06_paradigms.py          # prints the numbers and writes mt24_lab_episode06_paradigms.json

1. The pendulum's failure record (Sprint 18): exact period divided by T = 2*pi*sqrt(L/g), by release angle.
2. Sprint 16's simulation, same seed: years until a rival idea holds half of 1,000 scientists.
"""
import json
import os

import numpy as np
from scipy.special import ellipk

a = np.arange(0, 91)
r = 2 / np.pi * ellipk(np.sin(np.radians(a) / 2) ** 2)
edge = lambda tol: int(a[r - 1 <= tol].max())
out = {"angle": a.tolist(), "ratio": r.round(5).tolist(), "hold_1pct": edge(.01), "hold_5pct": edge(.05),
       "at_90": round(float(r[-1]), 3)}

rng = np.random.default_rng(16)


def half(c, n=1000, teach=0.6):
    new = rng.random(n) < 0.05                          # rivals
    for yr in range(1, 300):
        s = new.mean()
        gone = rng.random(n) < 1 / 30                   # retire
        new[gone] = rng.random(gone.sum()) < teach      # recruits
        new |= rng.random(n) < c * s                    # persuaded
        if new.mean() >= 0.5:
            return yr


out["years_to_half"] = {str(c): half(c) for c in (0.0, 0.05, 0.2)}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mt24_lab_episode06_paradigms.json"), "w"))
print("holds to 1%% up to %d deg, to 5%% up to %d deg; at 90 deg the true period is %.3f x the formula"
      % (out["hold_1pct"], out["hold_5pct"], out["at_90"]))
print("years until the rival holds half:", out["years_to_half"])
