import json, random
from collections import defaultdict
from pyshacl import validate
from rdflib import RDF, SH, Graph, Namespace

facts = defaultdict(set)                         # relation -> {(subject, object), ...}
for part in ("train", "valid", "test"):
    with open(f"FB15k-237/{part}.txt") as f:
        for line in f:
            s, relation, o = line.rstrip("\n").split("\t")
            facts[relation].add((s, o))
with open("FB15k-237/entity2wikidata.json") as f:
    label = {e: d["label"] for e, d in json.load(f).items()}

thing = {o for r in facts for _, o in facts[r]   # college majors, months, professions ...
         if r.endswith(("major_field_of_study", "climate/month", "person/profession"))}
for r in ("film/film/genre", "location/country/capital", "music/genre/parent_genre",
          "business/business_operation/industry", "people/ethnicity/people",
          "sports/sports_team/sport"):           # ... films, countries, genres, firms, teams
    thing |= {s for s, _ in facts["/" + r]}
place = {s for r in facts if r.startswith("/location/") for s, _ in facts[r]}
for r in ("location/contains", "country/capital"):
    place |= {o for _, o in facts["/location/" + r]}

shapes = Graph().parse(format="turtle", data="""
@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix : <http://ex.org/> .
:Person a sh:NodeShape ; sh:targetSubjectsOf :gender, :born_in ;
    sh:not [ sh:class :Thing ] ;                 # a person is not a film or a month
    sh:property [ sh:path :born_in ; sh:maxCount 1 ; sh:class :Place ] .""")
EX = Namespace("http://ex.org/")
def violations(born):                            # who breaks the shape?
    g = Graph()
    types = [(e, "Thing") for e in thing] + [(e, "Place") for e in place]
    for p, pairs in ((EX.gender, facts["/people/person/gender"]),
                     (EX.born_in, born), (RDF.type, types)):
        for s, o in pairs:
            g.add((EX[s], p, EX[o]))
    conforms, report, text = validate(g, shacl_graph=shapes)
    return [str(e).removeprefix(EX) for e in report.objects(None, SH.focusNode)]

born = sorted(facts["/people/person/place_of_birth"])
town = dict(born)
bad = violations(born)
odd = sorted(label[e] for e in set(bad) & thing)
print(f"{len(facts['/people/person/gender'])} have a gender, {len(born)} have a birthplace")
print(f"violations: {len(bad)} | not people: {len(odd)}, such as {', '.join(odd[-6:-2])}")
print("  town not marked as a place:", sorted(label[town[e]] for e in set(bad) - thing))

towns = list(town.values())
random.Random(56).shuffle(towns)                 # give everyone someone else's birthplace
mixed = dict(zip(town, towns))
changed = {e for e in town if mixed[e] != town[e]}
bad = violations(mixed.items())
print(f"birthplaces changed: {len(changed)} of {len(town)} | violations now: {len(bad)}")
print(f"changed entries that pass: {len(changed - set(bad))}")

# Output (Python 3.13.18, pyshacl 0.40.2, rdflib 7.6.0):
# 4530 have a gender, 2783 have a birthplace
# violations: 19 | not people: 17, such as marketing, nursing, philosophy, programmer
#   town not marked as a place: ['Neath', 'Neath']
# birthplaces changed: 2736 of 2783 | violations now: 19
# changed entries that pass: 2732
