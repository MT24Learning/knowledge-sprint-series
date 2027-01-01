import json, re
from rdflib import Graph, Namespace

FB = Namespace("http://fb.example")              # Freebase paths become web-style names
def facts(folder):
    for part in ("train", "valid", "test"):
        with open(f"{folder}/{part}.txt") as f:
            for line in f:
                yield tuple(line.rstrip("\n").split("\t"))

g = Graph()                                      # one graph of subject-predicate-object
for s, p, o in facts("FB15k-237"):
    g.add((FB[s], FB[p], FB[o]))
parent = {(s, p) for s, p, o in facts("FB15K")}  # the larger set it was cut from
nodes = g.all_nodes()
print(f"{len(g)} facts, {len(nodes)} things, {len(set(g.predicates()))} relations")

with open("FB15k-237/entity2wikidata.json") as f:
    info = json.load(f)                          # Wikidata labels and descriptions
ids = {d["label"]: e for e, d in info.items()}
NS = {"p": FB["/people/person/"]}
def american(e):                                 # ASK: is this pattern in the graph?
    return g.query("ASK { ?who p:nationality ?usa }", initNs=NS, initBindings={
        "who": FB[e], "usa": FB[ids["United States of America"]]}).askAnswer
print("Was Ronald Reagan American?", american(ids["Ronald Reagan"]))
president = re.compile(r"(?!wife).*(?<!Vice )President of the United States")
pres = [e for e, d in info.items() if FB[e] in nodes
        and (president.match(d["description"] or "")
             or d["label"] == "Joe Biden")]      # still filed as Vice President
no = [e for e in pres if not american(e)]
known = sum((e, "/people/person/nationality") in parent for e in no)
print(f"US presidents: {len(pres)} | answered False: {len(no)} | in parent set: {known}")

people = len(set(g.subjects(FB["/people/person/gender"])))
for rel in ("place_of_birth", "nationality"):    # people with no such fact at all
    gap = [r.who.removeprefix(FB) for r in g.query(f"""SELECT ?who {{
        ?who p:gender ?any FILTER NOT EXISTS {{ ?who p:{rel} ?x }} }}""", initNs=NS)]
    known = sum((e, f"/people/person/{rel}") in parent for e in gap)
    print(f"no {rel}: {len(gap)} of {people} | in parent set: {known}")

rows = list(g.query(f"""SELECT ?who (COUNT(?film) AS ?n) {{   # a join on ?film
    ?who <{FB['/film/director/film']}> ?film ;
         <{FB['/film/actor/film./film/performance/film']}> ?film
    }} GROUP BY ?who ORDER BY DESC(?n)"""))
print(f"directed and acted in one film: {len(rows)} people | most:",
      info[rows[0].who.removeprefix(FB)]["label"], rows[0].n)

# Output (Python 3.13.18, rdflib 7.6.0):
# 310116 facts, 14541 things, 237 relations
# Was Ronald Reagan American? False
# US presidents: 36 | answered False: 8 | in parent set: 8
# no place_of_birth: 1748 of 4530 | in parent set: 254
# no nationality: 86 of 4530 | in parent set: 20
# directed and acted in one film: 71 people | most: Alfred Hitchcock 14
