import csv
import networkx as nx

with open("airports.dat", encoding="utf-8") as f:
    port = {row[0]: row for row in csv.reader(f)}    # id -> name, city, country, code ...
G = nx.Graph()
with open("routes.dat", encoding="utf-8") as f:
    for row in csv.reader(f):                        # one airline's route per row, June 2014
        a, b, stops = row[3], row[5], row[7]
        if stops == "0" and a in port and b in port and a != b:
            G.add_edge(a, b)                         # joined by a direct flight
G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
n = len(G)
print(f"{n} airports, {G.number_of_edges()} direct links")

hops = [d for _, row in nx.all_pairs_shortest_path_length(G) for d in row.values()]
print(f"flights between two airports: mean {sum(hops) / (n * (n - 1)):.2f}, most {max(hops)}")

def rank(score, x):                                  # 1 = highest
    return 1 + sum(v > score[x] for v in score.values())
def top(score, k):
    return sorted(score, key=score.get, reverse=True)[:k]
def cut_off(x):                                      # airports cut from the rest without x
    rest = G.subgraph(set(G) - {x})
    return len(rest) - max(map(len, nx.connected_components(rest)))

links = dict(G.degree)                               # how many airports it flies to
between = nx.betweenness_centrality(G)               # share of shortest paths through it
R = G.copy()                                         # same link counts, partners shuffled
nx.double_edge_swap(R, nswap=10 * R.number_of_edges(), max_tries=10**7, seed=58)
random_map = nx.betweenness_centrality(R)

print("                links (rank) | on shortest paths (rank) | without it, cut off")
for x in top(links, 2) + top(between, 3):
    print(f"{port[x][4]} {port[x][2]:11} {links[x]:5} {f'({rank(links, x)})':6}"
          f" | {between[x]:17.1%} {f'({rank(between, x)})':6} | {cut_off(x):8}")
best = set(top(links, 25))
print("25 best connected, also in the top 25 by shortest paths:",
      f"{len(best & set(top(between, 25)))} | random map: {len(best & set(top(random_map, 25)))}")

# Output (Python 3.13.18, networkx 3.7):
# 3188 airports, 18833 direct links
# flights between two airports: mean 3.96, most 12
#                 links (rank) | on shortest paths (rank) | without it, cut off
# AMS Amsterdam     248 (1)    |              5.2% (6)    |        0
# FRA Frankfurt     244 (2)    |              5.3% (5)    |        0
# CDG Paris         240 (3)    |              6.5% (1)    |        1
# LAX Los Angeles   148 (24)   |              6.1% (2)    |        6
# ANC Anchorage      34 (284)  |              5.9% (3)    |       87
# 25 best connected, also in the top 25 by shortest paths: 14 | random map: 23
