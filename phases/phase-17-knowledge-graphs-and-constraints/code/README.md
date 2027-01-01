# Phase 17 · Runnable code

The code printed in the Try It box of each sprint image of Phase 17, Knowledge Graphs & Constraints, as files you can run. Each file is the script whose output is printed on its image and ends with that output, as comment lines. Archived on Zenodo in the Phase 17 record, with the phase PDF: [10.5281/zenodo.25867196](https://doi.org/10.5281/zenodo.25867196) (all versions: [10.5281/zenodo.25867195](https://doi.org/10.5281/zenodo.25867195)).

| Sprint | File | Run with |
|---|---|---|
| 54 · From Facts to a Knowledge Graph: Querying Linked Data | [`sprint54_from_facts_to_a_knowledge_graph.py`](sprint54_from_facts_to_a_knowledge_graph.py) | `.venv/bin/python sprint54_from_facts_to_a_knowledge_graph.py` |
| 55 · Schemas and Inference: What a Graph Can Conclude | [`sprint55_schemas_and_inference.py`](sprint55_schemas_and_inference.py) | `.venv/bin/python sprint55_schemas_and_inference.py` |
| 56 · Validating a Graph: Shapes and Constraints | [`sprint56_validating_a_graph_shapes_constraints.py`](sprint56_validating_a_graph_shapes_constraints.py) | `.venv/bin/python sprint56_validating_a_graph_shapes_constraints.py` |
| 57 · Predicting Missing Links: Knowledge Graph Embeddings | [`sprint57_predicting_missing_links_knowledge_graph_embeddings.py`](sprint57_predicting_missing_links_knowledge_graph_embeddings.py) | `.venv/bin/python sprint57_predicting_missing_links_knowledge_graph_embeddings.py` |
| 58 · Graph Algorithms: Paths, Reachability & Centrality | [`sprint58_graph_algorithms_paths_reachability_centrality.py`](sprint58_graph_algorithms_paths_reachability_centrality.py) | `.venv/bin/python sprint58_graph_algorithms_paths_reachability_centrality.py` |

## Run it

```sh
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
# then download the data (next section) into this folder
.venv/bin/python sprint54_from_facts_to_a_knowledge_graph.py
```

On Windows, write `.venv\Scripts\python` in place of `.venv/bin/python`.

## Data

The data are not stored in this repository; each source keeps its own terms. Every address is fixed to one commit or release, so the files do not change:

```sh
KG=https://raw.githubusercontent.com/villmow/datasets_knowledge_embedding/9e392453d6804d1f51c13e5650ae58ed48b638d5
GO=https://github.com/geneontology/go-ontology/releases/download/v2026-12-21
GE=https://raw.githubusercontent.com/geneontology/go-ontology/v2026-12-21/src/ontology
OF=https://raw.githubusercontent.com/jpatokal/openflights/2e38b7b630b1ad1341e36357ede6eb8b8247d544/data
mkdir -p FB15K FB15k-237 WN18 WN18RR
for f in train.txt valid.txt test.txt entity2wikidata.json; do curl -sSfL -o FB15k-237/$f $KG/FB15k-237/$f; done
for f in train valid test; do curl -sSfL -o FB15K/$f.txt $KG/FB15K/$f.txt; done
for d in WN18 WN18RR; do for f in train valid test; do curl -sSfL -o $d/$f.txt $KG/$d/original/$f.txt; done; done
curl -sSfL -o go-basic.obo $GO/go-basic.obo
curl -sSfL -o go-edit.obo $GE/go-edit.obo
curl -sSfLO $OF/routes.dat
curl -sSfLO $OF/airports.dat
sha256sum --check data.sha256
```

- Sprints 54 and 56: FB15k-237 (Toutanova & Chen 2015), cut from FB15k (Bordes et al. 2013), both taken from Freebase. `entity2wikidata.json`, by the owner of [datasets_knowledge_embedding](https://github.com/villmow/datasets_knowledge_embedding), gives each Freebase identifier a Wikidata label. The `FB15k-237` facts equal the files published with ConvE (Dettmers et al. 2018).
- Sprint 55: the [Gene Ontology release of 21 December 2026](https://github.com/geneontology/go-ontology/releases/tag/v2026-12-21): `go-basic.obo` is the release, `go-edit.obo` the editors' file it is built from. CC BY 4.0.
- Sprint 57: links from WordNet: WN18, built by Bordes, Glorot, Weston & Bengio (2014, *Machine Learning* 94) and used by Bordes et al. (2013), and WN18RR (Dettmers et al. 2018). The script uses the files in the folder `original`, whose identifiers give the published 40,943 items; the versions with names split 161 of these items into several names.
- Sprint 58: `routes.dat` and `airports.dat` from [OpenFlights](https://openflights.org/data.php), Open Database License. The route data stop in June 2014 and are of historical value only.

## Versions

First run: Python 3.13.18, rdflib 7.6.0, owlrl 7.6.2, pyshacl 0.40.2, numpy 2.5.3, pandas 3.0.5, networkx 3.7. `requirements.txt` pins these versions.

Checked on 22 December 2026, in one fresh environment built from `requirements.txt` with freshly downloaded data: Python 3.13.18 with the pinned versions. Every printed line matches the image.

A later version of a library may change the numbers; the pinned versions reproduce the image.

## Notes

- Running times on two CPU cores: Sprint 57 about 2.5 minutes, Sprint 58 about one minute, the others a few seconds each.
- Sprint 54: the presidents are the entries that the label file describes as President of the United States, plus Joe Biden, whom it still describes as Vice President. The script loads the FB15k-237 facts into rdflib and asks its questions in SPARQL; FB15k is read as plain sets, only to look up the missing facts.
- Sprint 56: `thing` and `place` are built from other facts about the same identifier, not from the labels, so philosophy counts as a thing because people studied it. Neither list is complete: the Bee Gees, recorded with a gender, pass as a person.
- Sprint 57: one small model (50 complex numbers per item, 10 passes) and one seed (57). The score depends on both; the published models are larger.
- Sprint 58: the random map depends on the seed (58) and keeps every airport's number of links. Panel 4 of the image comes from 300 more maps made in the same way.
- Some numbers on the images are not printed by these scripts, for example the join details of Sprint 54's figure, the parents histogram and the typed and added links in Sprint 55, the rule across two facts in Sprint 56, the backwards rule and the mean reciprocal rank in Sprint 57, and the 300 maps, the other airports cut off and the count of 329 cut points in Sprint 58. They were computed from the same files and checked with a second method.

## Licence

The code in this folder is licensed under the [MIT License](../../../LICENSE-CODE). The images and texts of the series stay under CC BY-NC-SA 4.0 ([LICENSE](../../../LICENSE)).

[← Phase 17](../README.md)
