<sub>[← Phase 15](../phase-15-structured-claims-and-ground-truth/README.md) · [All phases](../../README.md) · [Phase 17 →](../phase-17-knowledge-graphs-and-constraints/README.md)</sub>

# Phase 16 · Causality & Information Theory

**Sprints 49–53 of 90** · first published 25 November 2026 · archived on Zenodo, DOI [10.5281/zenodo.25205620](https://doi.org/10.5281/zenodo.25205620)

> A hospital sample, a pooled table, a borrowed control group, bits per letter and a hidden U shape: five checks on real data.

**Full text on the website.** Every image of this phase is also written out as text, ready to read, search and quote: [Phase 16 summary](https://mt24learning.github.io/knowledge-sprint-series/phases/16/) · [Sprint 49](https://mt24learning.github.io/knowledge-sprint-series/sprints/49/) · [Sprint 50](https://mt24learning.github.io/knowledge-sprint-series/sprints/50/) · [Sprint 51](https://mt24learning.github.io/knowledge-sprint-series/sprints/51/) · [Sprint 52](https://mt24learning.github.io/knowledge-sprint-series/sprints/52/) · [Sprint 53](https://mt24learning.github.io/knowledge-sprint-series/sprints/53/)

## Phase summary

<a href="MT24_Learning_Phase16_Summary.png"><img src="MT24_Learning_Phase16_Summary.png" width="760" alt="Phase 16 summary page: Causality & Information Theory, 5 sprints, with what each sprint covers, what I can now do, mistakes avoided and the phase project."></a>

**One result checked in this phase:** In the counts of Roberts et al. (1978), two diseases give an odds ratio of 1.06 across 2,784 people and 4.06 among the 257 who had been in hospital.

## Sprints

### Sprint 49/90 · Correlation, Independence & Causal Graphs

> *Two unlinked causes can look linked once you keep only the cases that share their effect.*

<a href="MT24_Learning_Phase16_Sprint49_Correlation_Independence_Causal_Graphs.png"><img src="MT24_Learning_Phase16_Sprint49_Correlation_Independence_Causal_Graphs.png" width="760" alt="Sprint 49 of 90 infographic: Correlation, Independence & Causal Graphs. Two unlinked causes can look linked once you keep only the cases that share their effect."></a>

**Covers.** What independence and conditional independence mean, why zero correlation is not independence, the three junctions of a causal graph (chain, fork, collider), and how keeping only the cases that share an effect builds a link.

**Try it.** In the counts of Roberts et al. (1978), as printed by Sackett (1979), locomotor and respiratory disease give an odds ratio of 1.06 across 2,784 people and 4.06 among the 257 who had been in hospital (p = 0.023); outside hospital it is 0.81, and the Mantel–Haenszel odds ratio pooled over both groups is 1.06.

**Full text.** [Sprint 49 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/49/)

**Run it.** [`sprint49_correlation_independence_causal_graphs.py`](code/sprint49_correlation_independence_causal_graphs.py) · [versions, data and steps](code/README.md)

### Sprint 50/90 · Confounding & Simpson's Paradox

> *A gap in the pooled numbers can vanish, or flip, inside every group.*

<a href="MT24_Learning_Phase16_Sprint50_Confounding_Simpsons_Paradox.png"><img src="MT24_Learning_Phase16_Sprint50_Confounding_Simpsons_Paradox.png" width="760" alt="Sprint 50 of 90 infographic: Confounding & Simpson's Paradox. A gap in the pooled numbers can vanish, or flip, inside every group."></a>

**Covers.** What a confounder is, how a gap in pooled rates can vanish or flip inside every group, why pooled rates are averages weighted by group sizes, and how a causal graph decides which table answers the question.

**Try it.** In Berkeley's 1973 admissions (six largest departments) men were admitted at 44.5% and women at 30.4%, yet women led in 4 of 6 departments and the Mantel–Haenszel odds ratio men/women is 0.90; at the men's mix of departments, women's rates give 51.6%. In the kidney-stone comparison of Charig et al. (1986), not a randomised trial, open surgery does better for small and for large stones and worse pooled: 78.0% against 82.6%.

**Full text.** [Sprint 50 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/50/)

**Run it.** [`sprint50_confounding_simpsons_paradox.py`](code/sprint50_confounding_simpsons_paradox.py) · [versions, data and steps](code/README.md)

### Sprint 51/90 · Identifying a Causal Effect from Observational Data

> *A bigger comparison group cannot fix the wrong comparison.*

<a href="MT24_Learning_Phase16_Sprint51_Identifying_Causal_Effect_Observational_Data.png"><img src="MT24_Learning_Phase16_Sprint51_Identifying_Causal_Effect_Observational_Data.png" width="760" alt="Sprint 51 of 90 infographic: Identifying a Causal Effect from Observational Data. A bigger comparison group cannot fix the wrong comparison."></a>

**Covers.** When data plus stated assumptions identify a causal effect: no unmeasured confounding, overlap and a well-defined treatment, back-door adjustment, the propensity score with an overlap check, and forty years of tests against LaLonde's job-training experiment.

**Try it.** In the NSW experiment (445 people) training raised 1978 earnings by $1,794 (95% CI $479 to $3,109). With 15,992 CPS survey workers as controls the raw difference is −$8,498; regression on 8 covariates gives $699 and propensity weighting $1,782 on an effective 70 people. Both land inside the experiment's interval, but they estimate the effect only if no unmeasured confounder exists.

**Full text.** [Sprint 51 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/51/)

**Run it.** [`sprint51_identifying_causal_effect_observational_data.py`](code/sprint51_identifying_causal_effect_observational_data.py) · [versions, data and steps](code/README.md)

### Sprint 52/90 · Entropy: Measuring Uncertainty in Bits

> *Scored on the text it learned from, a model mistakes memory for English.*

<a href="MT24_Learning_Phase16_Sprint52_Entropy_Measuring_Uncertainty_in_Bits.png"><img src="MT24_Learning_Phase16_Sprint52_Entropy_Measuring_Uncertainty_in_Bits.png" width="760" alt="Sprint 52 of 90 infographic: Entropy: Measuring Uncertainty in Bits. Scored on the text it learned from, a model mistakes memory for English."></a>

**Covers.** Surprise and entropy in bits, why a model scored on the text it counted mistakes memory for structure, held-out cross-entropy as an upper bound on the entropy rate, and what compressors and Shannon's guessing game show.

**Try it.** On Moby-Dick (27 symbols: letters and space) a counter with 7 letters of context scores 0.98 bits per letter on the text it counted; with smoothing a = 2 it scores 2.29 on the held-out last 10% and is lowest there at 2.02 bits with 4 letters of context. The one-bit figure comes from human prediction with 100 letters of context.

**Full text.** [Sprint 52 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/52/)

**Run it.** [`sprint52_entropy_measuring_uncertainty_in_bits.py`](code/sprint52_entropy_measuring_uncertainty_in_bits.py) · [versions, data and steps](code/README.md)

### Sprint 53/90 · Mutual Information: Dependence Beyond Correlation

> *Correlation sees lines; information sees any pattern.*

<a href="MT24_Learning_Phase16_Sprint53_Mutual_Information_Dependence_Beyond_Correlation.png"><img src="MT24_Learning_Phase16_Sprint53_Mutual_Information_Dependence_Beyond_Correlation.png" width="760" alt="Sprint 53 of 90 infographic: Mutual Information: Dependence Beyond Correlation. Correlation sees lines; information sees any pattern."></a>

**Covers.** Mutual information as the bits one variable saves on another, why it catches U shapes and cycles that correlation misses, plug-in estimation with bins, and how shuffled copies show the upward bias of plug-in estimates on limited data.

**Try it.** On 1,461 days of Seattle weather (2012–2015, NOAA data transformed for teaching) month and a wet day have r = −0.03 yet share 0.108 bits, 11% of the wet-day entropy; the largest of 1,000 shuffles reached 0.017. For month and maximum temperature the shuffles average 0.050 bits, close to the bias formula's 0.049.

**Full text.** [Sprint 53 on the website](https://mt24learning.github.io/knowledge-sprint-series/sprints/53/)

**Run it.** [`sprint53_mutual_information_dependence_beyond_correlation.py`](code/sprint53_mutual_information_dependence_beyond_correlation.py) · [versions, data and steps](code/README.md)

## Cite this phase

```text
Tahri, M. (2026). MT24 Learning — Knowledge Sprint Series, Phase 16: Causality & Information Theory (Version 1.0) [Educational resource]. Zenodo. https://doi.org/10.5281/zenodo.25205620
```

This DOI points to version 1.0, the edition archived as first published. To cite every version of this phase, use the concept DOI [10.5281/zenodo.25205619](https://doi.org/10.5281/zenodo.25205619).

---

<sub>[← Phase 15](../phase-15-structured-claims-and-ground-truth/README.md) · [All phases](../../README.md) · [Phase 17 →](../phase-17-knowledge-graphs-and-constraints/README.md)</sub>
