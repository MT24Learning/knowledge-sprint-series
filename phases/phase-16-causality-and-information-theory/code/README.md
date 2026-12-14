# Phase 16 · Runnable code

The code printed in the Try It box of each sprint image of Phase 16, Causality & Information Theory, as files you can run. Each file is the script whose output is printed on its image and ends with that output, as comment lines. Archived on Zenodo in the Phase 16 record, with the phase PDF: [10.5281/zenodo.25205620](https://doi.org/10.5281/zenodo.25205620) (all versions: [10.5281/zenodo.25205619](https://doi.org/10.5281/zenodo.25205619)).

| Sprint | File | Run with |
|---|---|---|
| 49 · Correlation, Independence & Causal Graphs | [`sprint49_correlation_independence_causal_graphs.py`](sprint49_correlation_independence_causal_graphs.py) | `.venv/bin/python sprint49_correlation_independence_causal_graphs.py` |
| 50 · Confounding & Simpson's Paradox | [`sprint50_confounding_simpsons_paradox.py`](sprint50_confounding_simpsons_paradox.py) | `.venv/bin/python sprint50_confounding_simpsons_paradox.py` |
| 51 · Identifying a Causal Effect from Observational Data | [`sprint51_identifying_causal_effect_observational_data.py`](sprint51_identifying_causal_effect_observational_data.py) | `.venv/bin/python sprint51_identifying_causal_effect_observational_data.py` |
| 52 · Entropy: Measuring Uncertainty in Bits | [`sprint52_entropy_measuring_uncertainty_in_bits.py`](sprint52_entropy_measuring_uncertainty_in_bits.py) | `.venv/bin/python sprint52_entropy_measuring_uncertainty_in_bits.py` |
| 53 · Mutual Information: Dependence Beyond Correlation | [`sprint53_mutual_information_dependence_beyond_correlation.py`](sprint53_mutual_information_dependence_beyond_correlation.py) | `.venv/bin/python sprint53_mutual_information_dependence_beyond_correlation.py` |

## Run it

```sh
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -c "import nltk; nltk.download('gutenberg')"   # once, for Sprint 52
.venv/bin/python sprint51_identifying_causal_effect_observational_data.py
```

On Windows, write `.venv\Scripts\python` in place of `.venv/bin/python`.

## Data

The data are not stored in this repository; each source keeps its own terms. Sprints 49 and 50 carry their counts in the code; the other three read files that come with a pinned package or with NLTK's corpus collection:

- Sprint 49: the counts of Roberts, Spitzer, Delmore & Sackett (1978), as printed in Sackett (1979), Table 2: 2 784 people, 257 of them in hospital in the previous six months.
- Sprint 50: R's `UCBAdmissions` table (Bickel, Hammel & O'Connell 1975), six largest departments, and the kidney-stone counts of Charig et al. (1986).
- Sprint 51: `nsw_mixtape.dta` and `cps_mixtape.dta` from [causaldata 0.1.5](https://pypi.org/project/causaldata/0.1.5/): the NSW experiment as sampled by Dehejia & Wahba (445 people) and the CPS-1 comparison group (15 992 people).
- Sprint 52: `melville-moby_dick.txt` from the NLTK Gutenberg corpus, the same `gutenberg.zip` as [nltk_data commit 550b662](https://raw.githubusercontent.com/nltk/nltk_data/550b6625bcef1f2abff2ff770a5a0d272c9c6b2a/packages/corpora/gutenberg.zip) (the file of Phase 12). `nltk.download` saves it in `~/nltk_data` (on Windows, `%APPDATA%\nltk_data`) unless a writable NLTK data folder already exists.
- Sprint 53: `seattle-weather.csv` from [vega_datasets 0.9.0](https://pypi.org/project/vega-datasets/0.9.0/): Seattle daily weather, 2012–2015, from NOAA, transformed for teaching.

`data.sha256` lists their SHA-256 digests, with paths inside the environment's packages and inside the NLTK data folder. Check them from this folder with:

```sh
(cd .venv/lib/python3.13/site-packages && grep -e causaldata -e vega_datasets ../../../../data.sha256 | sha256sum --check)
(f=$PWD/data.sha256; cd ~/nltk_data && grep corpora/ "$f" | sha256sum --check)
```

## Versions

First run: Python 3.13.18, numpy 2.5.3, pandas 3.0.5, statsmodels 0.15.0, causaldata 0.1.5, nltk 3.10.4, vega_datasets 0.9.0. `requirements.txt` pins these versions. Sprints 49 and 50 need only Python's standard library.

Checked on 14 December 2026, in one fresh environment built from `requirements.txt`: Python 3.13.18 with the pinned versions. Every printed line matches the image.

A later version of a library may change the numbers; the pinned versions reproduce the image.

## Notes

- Sprint 51: causaldata stores `age` and `educ` as int8, so `age**2`, `age**3` and `educ**2` overflow unless the columns are first converted to float (the `astype(float)` line).
- Sprint 52: the held-out scores depend on the smoothing constant `a` (2.0 here). The compressor sizes come from Python's own `zlib`, `lzma` and `bz2` modules.
- Sprint 53: the shuffle maxima depend on the seed (53) and the order of the draws. `pd.qcut` makes decile bins of uneven size because many temperatures tie.

## Licence

The code in this folder is licensed under the [MIT License](../../../LICENSE-CODE). The images and texts of the series stay under CC BY-NC-SA 4.0 ([LICENSE](../../../LICENSE)).

[← Phase 16](../README.md)
