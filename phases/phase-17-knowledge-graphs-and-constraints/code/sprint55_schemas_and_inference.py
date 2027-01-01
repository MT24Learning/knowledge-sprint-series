from owlrl import DeductiveClosure, RDFS_Semantics
from rdflib import RDF, RDFS, Graph, Namespace

def read(path):                                  # live Gene Ontology terms
    terms = {}
    with open(path, encoding="utf-8") as f:
        for block in f.read().split("\n\n"):
            if block.startswith("[Term]\nid: GO:") and "\nis_obsolete: t" not in block:
                rows = [line.partition(": ")[::2] for line in block.split("\n")[1:]]
                t = {"is_a": [], "definition": []}
                for key, value in rows:
                    if key == "is_a":
                        t["is_a"].append(value.split()[0])
                    elif key == "intersection_of":
                        t["definition"].append(value)
                terms[rows[0][1]] = t | {"name": rows[1][1]}
    return terms

go = read("go-basic.obo")                        # the release
roots = sum(not t["is_a"] for t in go.values())
many = sum(len(t["is_a"]) > 1 for t in go.values())
print(f"{len(go)} terms, {roots} roots, {many} ({many / len(go):.1%}) with 2+ parents")

above, depth = {}, {}                            # is_a is transitive: climb to the root
def climb(k):
    if k not in above:
        up = [p for p in go[k]["is_a"] if climb(p)]
        above[k] = set(up).union(*(above[p] for p in up))
        depth[k] = max((depth[p] + 1 for p in up), default=0)
    return True
links = sum(len(t["is_a"]) for k, t in go.items() if climb(k))
implied, tree = sum(map(len, above.values())), sum(depth.values())
print(f"{links} is_a links imply {implied} ancestor facts")
print(f"the best one-parent tree keeps {tree} of them ({tree / implied:.1%})")
draft = read("go-edit.obo")                      # the editors' file, before reasoning
bare = [k for k, t in draft.items() if not any(p in draft for p in t["is_a"])]
defined = [k for k in bare if draft[k]["definition"]]
placed = sum(bool(go[k]["is_a"]) for k in defined)
print(f"no GO parent typed: {len(bare)} | defined: {len(defined)} | placed: {placed}")
two = go["GO:0019319"]                           # hexose biosynthetic process
print("two parents:", " + ".join(go[p]["name"] for p in two["is_a"]))

EX, g = Namespace("http://ex.org/"), Graph()     # one real row of FB15k-237, one rule
g.add((EX.philosophy, EX.place_of_birth, EX.Halle))
g.add((EX.place_of_birth, RDFS.domain, EX.Person))
DeductiveClosure(RDFS_Semantics).expand(g)
print("is philosophy a Person?", (EX.philosophy, RDF.type, EX.Person) in g)

# Output (Python 3.13.18, owlrl 7.6.2, rdflib 7.6.0):
# 37875 terms, 3 roots, 14524 (38.3%) with 2+ parents
# 56975 is_a links imply 350858 ancestor facts
# the best one-parent tree keeps 232547 of them (66.3%)
# no GO parent typed: 14064 | defined: 14061 | placed: 14061
# two parents: hexose metabolic process + monosaccharide biosynthetic process
# is philosophy a Person? True
