"""Episode 8: the merge ladder on the bench, the two trees, and how versions sort (Sprints 23-25). Standard library + packaging."""
import re
from collections import Counter

from packaging.version import Version as V

vocab = {"l o w _": 5, "l o w e r _": 2, "n e w e s t _": 6, "w i d e s t _": 3}      # Sennrich et al. (2016)


def merge(pair, w):
    return re.sub(rf"(?<!\S){re.escape(' '.join(pair))}(?!\S)", "".join(pair), w)


size = lambda: sum(len(w.split()) * n for w, n in vocab.items())
print("symbols", size())
for step in range(1, 11):
    pairs = Counter()
    for w, n in vocab.items():
        s = w.split()
        for p in zip(s, s[1:]):
            pairs[p] += n
    best = max(pairs, key=pairs.get)
    vocab = {merge(best, w): n for w, n in vocab.items()}
    print(step, "+".join(best), pairs[best], "symbols", size(), "|", next(w for w in vocab if w.replace(" ", "") == "newest_"))
print("2+3*4 =", 2 + 3 * 4, " (2+3)*4 =", (2 + 3) * 4)
print(sorted(["1.10", "1.9"]), sorted(["1.10", "1.9"], key=V))
