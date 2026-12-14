import numpy as np, pandas as pd
from vega_datasets import local_data

w = local_data.seattle_weather()             # one row per day, 2012-2015
month = w.date.dt.month
wet = (w.precipitation > 0).astype(int)      # 1 if precipitation recorded
tmin = pd.qcut(w.temp_min, 10, labels=False)   # deciles; ties: uneven
tmax = pd.qcut(w.temp_max, 10, labels=False)
print(f"{len(w)} days, {w.date.min():%Y-%m-%d} to {w.date.max():%Y-%m-%d}")

def H(*cols):                                # plug-in entropy, bits
    _, n = np.unique(np.column_stack(cols), axis=0, return_counts=True)
    p = n / n.sum()
    return -(p * np.log2(p)).sum()

def mi(x, y):                                # I(X;Y) = H(X) + H(Y) - H(X,Y)
    return H(x) + H(y) - H(x, y)

rng = np.random.default_rng(53)
pairs = {"month, wet day": (month, wet, month, wet),
         "month, max temp": (month, w.temp_max, month, tmax),
         "min temp, max temp": (w.temp_min, w.temp_max, tmin, tmax)}
print(f"{'pair':19} {'r':>6} {'MI bits':>8} {'of H(Y)':>8}"
      f" {'shuffle max':>12}")
for name, (x, y, xb, yb) in pairs.items():
    r = np.corrcoef(x, y)[0, 1]              # Pearson r on the raw values
    I = mi(xb, yb)                           # MI on the bins
    null = [mi(rng.permutation(xb), yb) for _ in range(1000)]  # no link
    print(f"{name:19} {r:6.2f} {I:8.3f} {I / H(yb):8.0%} {max(null):12.3f}")

null = [mi(rng.permutation(month), tmax) for _ in range(1000)]
bias = (12 - 1) * (10 - 1) / (2 * len(w) * np.log(2))
print(f"shuffled month vs max temp: mean MI {np.mean(null):.3f} bits")
print(f"bias formula (12-1)(10-1)/(2 n ln 2): {bias:.3f} bits")

# Output (Python 3.13.18, numpy 2.5.3, pandas 3.0.5, vega_datasets 0.9.0):
# 1461 days, 2012-01-01 to 2015-12-31
# pair                     r  MI bits  of H(Y)  shuffle max
# month, wet day       -0.03    0.108      11%        0.017
# month, max temp       0.15    1.004      30%        0.086
# min temp, max temp    0.88    1.044      32%        0.068
# shuffled month vs max temp: mean MI 0.050 bits
# bias formula (12-1)(10-1)/(2 n ln 2): 0.049 bits
