from math import comb, exp, log, sqrt
from statistics import NormalDist

# Roberts et al. (1978), as printed in Sackett (1979), Table 2
# cells: resp+loco, resp only, loco only, neither
# L|R: share with locomotor disease among respiratory cases
ALL = (17, 207, 184, 2376)   # general-population sample, 2 784
HOSP = (5, 15, 18, 219)      # of them, in hospital in last 6 months
REST = tuple(x - h for x, h in zip(ALL, HOSP))
Z = NormalDist().inv_cdf(0.975)

def odds_ratio(t):           # sample OR with Woolf 95% CI
    a, b, c, d = t
    r, se = a * d / (b * c), sqrt(1/a + 1/b + 1/c + 1/d)
    return r, exp(log(r) - Z * se), exp(log(r) + Z * se)

def fisher_p(t):             # two-sided exact test
    a, b, c, d = t
    n, r1, c1 = a + b + c + d, a + b, a + c
    pmf = lambda k: comb(r1, k) * comb(n - r1, c1 - k) / comb(n, c1)
    p0, ks = pmf(a), range(max(0, c1 - n + r1), min(r1, c1) + 1)
    return sum(p for k in ks if (p := pmf(k)) <= p0 * (1 + 1e-7))

print("group       n   L|R   L|noR      p   OR (95% CI)")
for name, t in [("all", ALL), ("hospital", HOSP), ("not hosp", REST)]:
    a, b, c, d = t
    r, lo, hi = odds_ratio(t)
    print(f"{name:9}{sum(t):5}  {a/(a+b):5.1%}  {c/(c+d):5.1%}"
          f"  {fisher_p(t):.3f}  {r:.2f} ({lo:.2f}-{hi:.2f})")

mh = (sum(t[0] * t[3] / sum(t) for t in (HOSP, REST))
      / sum(t[1] * t[2] / sum(t) for t in (HOSP, REST)))
print(f"pooled over both strata (Mantel-Haenszel): OR {mh:.2f}")
for name, n, h in zip(["both", "resp", "loco", "none"], ALL, HOSP):
    print(f"admitted | {name:4}: {h:3}/{n:<4} = {h/n:5.1%}")

# Output (Python 3.13.18):
# group       n   L|R   L|noR      p   OR (95% CI)
# all       2784   7.6%   7.2%  0.788  1.06 (0.63-1.78)
# hospital   257  25.0%   7.6%  0.023  4.06 (1.32-12.43)
# not hosp  2527   5.9%   7.1%  0.570  0.81 (0.44-1.49)
# pooled over both strata (Mantel-Haenszel): OR 1.06
# admitted | both:   5/17   = 29.4%
# admitted | resp:  15/207  =  7.2%
# admitted | loco:  18/184  =  9.8%
# admitted | none: 219/2376 =  9.2%
