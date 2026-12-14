import numpy as np, pandas as pd, statsmodels.api as sm
from causaldata import cps_mixtape, nsw_mixtape

nsw = nsw_mixtape.load_pandas().data       # NSW experiment (Dehejia-Wahba)
cps = cps_mixtape.load_pandas().data       # CPS-1 comparison group
t, c0 = nsw[nsw.treat == 1], nsw[nsw.treat == 0]
eff = t.re78.mean() - c0.re78.mean()
se = np.sqrt(t.re78.var() / len(t) + c0.re78.var() / len(c0))
print(f"experiment     n {len(nsw):5}  effect {eff:7.0f}"
      f"  95% CI {eff - 1.96 * se:.0f} to {eff + 1.96 * se:.0f}")

d = pd.concat([t, cps.assign(treat=0)], ignore_index=True)
X = ["age", "educ", "black", "hisp", "marr", "nodegree", "re74", "re75"]
d[X] = d[X].astype(float)         # int8 overflows: age**2, age**3, educ**2
naive = t.re78.mean() - cps.re78.mean()
print(f"naive vs CPS   n {len(d):5}  effect {naive:7.0f}")
ols = sm.OLS(d.re78, sm.add_constant(d[["treat"] + X])).fit()
print(f"regression on 8 covariates   effect {ols.params['treat']:7.0f}")

# propensity score p = P(treat | X), Dehejia-Wahba specification
d = d.assign(age2=d.age**2, age3=d.age**3, educ2=d.educ**2,
             u74=1.0 * (d.re74 == 0), u75=1.0 * (d.re75 == 0),
             er74=d.educ * d.re74)
Z = X + ["age2", "age3", "educ2", "u74", "u75", "er74"]
logit = sm.Logit(d.treat, sm.add_constant(d[Z]))
d["p"] = logit.fit(disp=0, maxiter=100).predict()
tr, co = d[d.treat == 1], d[d.treat == 0]

for name, cc in [("all CPS", co), ("overlap", co[co.p >= tr.p.min()])]:
    w = cc.p / (1 - cc.p)                   # ATT weights for controls
    att = tr.re78.mean() - (w * cc.re78).sum() / w.sum()
    ess = w.sum() ** 2 / (w**2).sum()       # effective sample size
    print(f"weighting, {name:8} effect {att:7.0f}"
          f"  controls {len(cc):5}  ESS {ess:.0f}")
print(f"CPS with p < 0.01: {(co.p < 0.01).sum()} of {len(co)}")
print(f"1975 earnings: trainees {tr.re75.mean():.0f}"
      f"  CPS {co.re75.mean():.0f}")

# Output (Python 3.13.18, pandas 3.0.5, numpy 2.5.3, statsmodels 0.15.0, causaldata 0.1.5):
# experiment     n   445  effect    1794  95% CI 479 to 3109
# naive vs CPS   n 16177  effect   -8498
# regression on 8 covariates   effect     699
# weighting, all CPS  effect    1782  controls 15992  ESS 70
# weighting, overlap  effect    1860  controls  3856  ESS 69
# CPS with p < 0.01: 14827 of 15992
# 1975 earnings: trainees 1532  CPS 13651
