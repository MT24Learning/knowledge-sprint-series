import bz2, lzma, math, re, zlib
from collections import Counter
from nltk.corpus import gutenberg  # once: nltk.download("gutenberg")

raw = gutenberg.raw("melville-moby_dick.txt")
s = re.sub(r"[^a-z]+", " ", raw.lower()).strip()    # 26 letters + space
print(f"{len(s)} characters, {len(set(s))} symbols,"
      f" max {math.log2(27):.2f} bits")

def counts(t, k):            # (k+1)-letter strings and their k-letter heads
    ends = range(len(t) - k)
    return (Counter(t[i:i + k + 1] for i in ends),
            Counter(t[i:i + k] for i in ends))

def h_in_sample(t, k):                 # plug-in H(next letter | k letters)
    g, c = counts(t, k); n = sum(g.values())
    return -sum(v / n * math.log2(v / c[x[:-1]]) for x, v in g.items())

cut = int(0.9 * len(s)); train, test = s[:cut], s[cut:]
G, C = zip(*[counts(train, k) for k in range(9)])

def h_held_out(K, a=2.0):              # bits per letter on unseen text
    bits = 0.0
    for i in range(K, len(test)):
        p = 1 / 27                     # blend each order with the one below
        for k in range(K + 1):
            g, c = test[i - k:i + 1], test[i - k:i]
            p = (G[k][g] + a * p) / (C[k][c] + a)
        bits -= math.log2(p)
    return bits / (len(test) - K)

print("context  in-sample  held-out")
for k in range(9):
    print(f"{k:5}  {h_in_sample(s, k):9.2f} {h_held_out(k):9.2f}")
b = s.encode()
packers = {"zlib": zlib.compress, "lzma": lzma.compress, "bz2": bz2.compress}
print(" · ".join(f"{name} {8 * len(f(b)) / len(s):.2f}"
                 for name, f in packers.items()), "bits per character")

# Output (Python 3.13.18, nltk 3.10.4, corpus: NLTK gutenberg):
# 1170352 characters, 27 symbols, max 4.75 bits
# context  in-sample  held-out
#     0       4.09      4.08
#     1       3.32      3.30
#     2       2.72      2.71
#     3       2.18      2.22
#     4       1.82      2.02
#     5       1.53      2.03
#     6       1.25      2.14
#     7       0.98      2.29
#     8       0.72      2.45
# zlib 2.95 · lzma 2.42 · bz2 2.25 bits per character
