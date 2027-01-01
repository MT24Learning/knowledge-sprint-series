<sub>[← Phase 16](../phase-16-causality-and-information-theory/README.md) · [All phases](../../README.md)</sub>

# Phase 17 · Knowledge Graphs & Constraints

**Sprints 54–58 of 90** · first published 23 December 2026 · archived on Zenodo, DOI [10.5281/zenodo.25867196](https://doi.org/10.5281/zenodo.25867196)

> A missing nationality, a term with two parents, shuffled birthplaces, answers seen in reverse and a small airport: five popular claims tested in code.

**Full text on the website.** Every image of this phase is also written out as text, ready to read, search and quote: [Phase 17 summary](https://mt24learning.github.io/knowledge-sprint-series/phases/17/) · [Sprint 54](https://mt24learning.github.io/knowledge-sprint-series/sprints/54/) · [Sprint 55](https://mt24learning.github.io/knowledge-sprint-series/sprints/55/) · [Sprint 56](https://mt24learning.github.io/knowledge-sprint-series/sprints/56/) · [Sprint 57](https://mt24learning.github.io/knowledge-sprint-series/sprints/57/) · [Sprint 58](https://mt24learning.github.io/knowledge-sprint-series/sprints/58/)

## Phase summary

<a href="MT24_Learning_Phase17_Summary.png"><img src="MT24_Learning_Phase17_Summary.png" width="760" alt="Phase 17 summary page: Knowledge Graphs & Constraints, 5 sprints, with what each sprint covers, what I can now do, mistakes avoided and the phase project."></a>

**One result checked in this phase:** In FB15k-237 I shuffled the birthplaces: 2,736 of 2,783 changed, and 2,732 of those entries passed my SHACL shape.

## Sprints

### Sprint 54/90 · From Facts to a Knowledge Graph: Querying Linked Data

> *“False” can mean the fact is missing from this copy.*

<a href="MT24_Learning_Phase17_Sprint54_From_Facts_to_a_Knowledge_Graph.png"><img src="MT24_Learning_Phase17_Sprint54_From_Facts_to_a_Knowledge_Graph.png" width="760" alt="Sprint 54 of 90 infographic: From Facts to a Knowledge Graph: Querying Linked Data. “False” can mean the fact is missing from this copy."></a>

**Covers.** Facts as subject, predicate and object, asking a graph with SPARQL (ASK, SELECT, NOT EXISTS), closed-world and open-world reading of a missing fact, and where the gaps of a test set come from.

**Try it.** FB15k-237 holds 310,116 facts cut from Freebase. Asked whether its 36 US presidents were American, it answers False for 8, Ronald Reagan included; FB15k, the larger set it was cut from, has all 8.

**Full text.** [Sprint 54 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/54/)

**Run it.** [`sprint54_from_facts_to_a_knowledge_graph.py`](code/sprint54_from_facts_to_a_knowledge_graph.py) · [versions, data and steps](code/README.md)

### Sprint 55/90 · Schemas and Inference: What a Graph Can Conclude

> *A reasoner writes down what the definitions already imply.*

<a href="MT24_Learning_Phase17_Sprint55_Schemas_and_Inference.png"><img src="MT24_Learning_Phase17_Sprint55_Schemas_and_Inference.png" width="760" alt="Sprint 55 of 90 infographic: Schemas and Inference: What a Graph Can Conclude. A reasoner writes down what the definitions already imply."></a>

**Covers.** What a schema adds to a graph, why a class hierarchy need not be a tree, how a reasoner places terms by their definitions, and why an RDFS rule infers and does not check.

**Try it.** In the Gene Ontology release of 21 December 2026, 38.3% of the 37,875 terms have two or more parents; the best tree with one parent per term keeps 66.3% of the 350,858 ancestor facts.

**Full text.** [Sprint 55 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/55/)

**Run it.** [`sprint55_schemas_and_inference.py`](code/sprint55_schemas_and_inference.py) · [versions, data and steps](code/README.md)

### Sprint 56/90 · Validating a Graph: Shapes and Constraints

> *A validator checks what the shape asks, not whether it is true.*

<a href="MT24_Learning_Phase17_Sprint56_Validating_a_Graph_Shapes_Constraints.png"><img src="MT24_Learning_Phase17_Sprint56_Validating_a_Graph_Shapes_Constraints.png" width="760" alt="Sprint 56 of 90 infographic: Validating a Graph: Shapes and Constraints. A validator checks what the shape asks, not whether it is true."></a>

**Covers.** SHACL shapes and their report, why valid data can still be wrong, the difference between inferring (OWL) and checking (SHACL), false alarms and escapes, and a rule across two facts.

**Try it.** A shape for the entries of FB15k-237 with a gender or a birthplace finds 19 violations, 17 of them entries that are not people. After a shuffle that changes 2,736 of 2,783 birthplaces it still finds 19, and 2,732 of the changed entries pass.

**Full text.** [Sprint 56 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/56/)

**Run it.** [`sprint56_validating_a_graph_shapes_constraints.py`](code/sprint56_validating_a_graph_shapes_constraints.py) · [versions, data and steps](code/README.md)

### Sprint 57/90 · Predicting Missing Links: Knowledge Graph Embeddings

> *The answer was in the training set, written backwards.*

<a href="MT24_Learning_Phase17_Sprint57_Predicting_Missing_Links_Knowledge_Graph_Embeddings.png"><img src="MT24_Learning_Phase17_Sprint57_Predicting_Missing_Links_Knowledge_Graph_Embeddings.png" width="760" alt="Sprint 57 of 90 infographic: Predicting Missing Links: Knowledge Graph Embeddings. The answer was in the training set, written backwards."></a>

**Covers.** Items and relations as lists of numbers (ComplEx), scoring a guess by its rank, how inverse relations leak test answers into training, and the repaired set WN18RR.

**Try it.** A small ComplEx model (50 complex numbers per item, 10 passes, one seed) gets 93% of its first answers right on WN18: 99% where the reversed fact is in training and 13% where it is not. On WN18RR it gets 37%.

**Full text.** [Sprint 57 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/57/)

**Run it.** [`sprint57_predicting_missing_links_knowledge_graph_embeddings.py`](code/sprint57_predicting_missing_links_knowledge_graph_embeddings.py) · [versions, data and steps](code/README.md)

### Sprint 58/90 · Graph Algorithms: Paths, Reachability & Centrality

> *The key crossroads is not always the best connected.*

<a href="MT24_Learning_Phase17_Sprint58_Graph_Algorithms_Paths_Reachability_Centrality.png"><img src="MT24_Learning_Phase17_Sprint58_Graph_Algorithms_Paths_Reachability_Centrality.png" width="760" alt="Sprint 58 of 90 infographic: Graph Algorithms: Paths, Reachability & Centrality. The key crossroads is not always the best connected."></a>

**Covers.** Shortest paths and reachability, betweenness centrality, comparing a real map with shuffled ones that keep every airport's number of links, and testing a hub by taking it away.

**Try it.** On 3,188 airports and 18,833 direct links (OpenFlights, June 2014, unweighted) Amsterdam is 1st by links and 6th by betweenness; Anchorage, 284th by links, is 3rd by betweenness, and closing it cuts off 87 airports.

**Full text.** [Sprint 58 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/58/)

**Run it.** [`sprint58_graph_algorithms_paths_reachability_centrality.py`](code/sprint58_graph_algorithms_paths_reachability_centrality.py) · [versions, data and steps](code/README.md)

## Cite this phase

```text
Tahri, M. (2026). MT24 Learning — Knowledge Sprint Series, Phase 17: Knowledge Graphs & Constraints (Version 1.0) [Educational resource]. Zenodo. https://doi.org/10.5281/zenodo.25867196
```

This DOI points to version 1.0, the edition archived as first published. To cite every version of this phase, use the concept DOI [10.5281/zenodo.25867195](https://doi.org/10.5281/zenodo.25867195).

---

<sub>[← Phase 16](../phase-16-causality-and-information-theory/README.md) · [All phases](../../README.md)</sub>
