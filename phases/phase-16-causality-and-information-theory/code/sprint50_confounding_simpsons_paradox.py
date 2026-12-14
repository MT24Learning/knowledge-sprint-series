from math import erfc, sqrt

# UC Berkeley 1973, six largest departments (R: datasets::UCBAdmissions)
# dept: (men admitted, men applied, women admitted, women applied)
D = {"A": (512, 825, 89, 108), "B": (353, 560, 17, 25),
     "C": (120, 325, 202, 593), "D": (138, 417, 131, 375),
     "E": (53, 191, 94, 393), "F": (22, 373, 24, 341)}

ma, mn, wa, wn = (sum(v[i] for v in D.values()) for i in range(4))
print(f"pooled  men {ma}/{mn} = {ma/mn:.1%}   women {wa}/{wn} = {wa/wn:.1%}")
print("dept    men  women  women's share  dept rate")
for d, (a1, n1, a2, n2) in D.items():
    print(f"{d}    {a1/n1:6.1%} {a2/n2:6.1%}    {n2/(n1+n2):6.1%}"
          f"     {(a1+a2)/(n1+n2):6.1%}")
# Mantel-Haenszel odds ratio (men vs women) within departments
num = den = s = e = v = 0.0
for a1, n1, a2, n2 in D.values():
    n, m = n1 + n2, a1 + a2
    num += a1 * (n2 - a2) / n
    den += a2 * (n1 - a1) / n
    s, e = s + a1, e + n1 * m / n
    v += n1 * n2 * m * (n - m) / (n * n * (n - 1))
chi2 = (abs(s - e) - 0.5) ** 2 / v        # continuity-corrected CMH
p = erfc(sqrt(chi2 / 2))                  # 1 degree of freedom
print(f"MH odds ratio men/women {num/den:.2f}   CMH p {p:.2f}")
# women's department rates, weighted by the men's mix of departments
std = sum(a2 / n2 * n1 for a1, n1, a2, n2 in D.values()) / mn
print(f"women at the men's mix {std:.1%}   (men {ma/mn:.1%})")

# Kidney stones, Charig et al. 1986: (successes, operations)
K = {"open": [(81, 87), (192, 263)], "keyhole": [(234, 270), (55, 80)]}
for t, ((s1, n1), (s2, n2)) in K.items():
    print(f"{t:8}small {s1/n1:.1%}  large {s2/n2:.1%}  "
          f"pooled {(s1+s2)/(n1+n2):.1%}  large stones {n2}/{n1+n2}")

# Output (Python 3.13.18):
# pooled  men 1198/2691 = 44.5%   women 557/1835 = 30.4%
# dept    men  women  women's share  dept rate
# A     62.1%  82.4%     11.6%      64.4%
# B     63.0%  68.0%      4.3%      63.2%
# C     36.9%  34.1%     64.6%      35.1%
# D     33.1%  34.9%     47.3%      34.0%
# E     27.7%  23.9%     67.3%      25.2%
# F      5.9%   7.0%     47.8%       6.4%
# MH odds ratio men/women 0.90   CMH p 0.23
# women at the men's mix 51.6%   (men 44.5%)
# open    small 93.1%  large 73.0%  pooled 78.0%  large stones 263/350
# keyhole small 86.7%  large 68.8%  pooled 82.6%  large stones 80/350
