# Phase 10 · Runnable code

The code printed in the Try It box of each sprint image of Phase 10, Neural Networks, as files you can run. Each file is copied from its image line by line and ends with the output printed on the image, as comment lines. Archived on Zenodo with the code of Phases 1–14: [10.5281/zenodo.24201674](https://doi.org/10.5281/zenodo.24201674) (all versions: [10.5281/zenodo.24201673](https://doi.org/10.5281/zenodo.24201673)).

| Sprint | File | Run with |
|---|---|---|
| 31 · From Perceptron to Multilayer Network | [`sprint31_from_perceptron_to_multilayer_network.py`](sprint31_from_perceptron_to_multilayer_network.py) | `.venv/bin/python sprint31_from_perceptron_to_multilayer_network.py` |
| 32 · How Networks Train: Backpropagation & Training Dynamics | [`sprint32_how_networks_train.py`](sprint32_how_networks_train.py) | `.venv/bin/python sprint32_how_networks_train.py` |

## Run it

```sh
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python sprint31_from_perceptron_to_multilayer_network.py
```

On Windows, write `.venv\Scripts\python` in place of `.venv/bin/python`.

## MT24 Lab, Episode 10

[`mt24_lab_episode10_networks.py`](mt24_lab_episode10_networks.py) gives the computed numbers shown in [Episode 10 of MT24 Lab](https://mt24learning.github.io/knowledge-sprint-series/lab/#episode-10): one neuron on the two light switches and the round from which it repeats itself, the hidden layer that folds the sheet, the slope checked two ways, the three step sizes, the start from zero, and the signal that fades through twelve layers. It uses the same packages and the seeds of the sprints, prints the numbers and writes them to a JSON file beside it. It is not part of the archived code.

## Versions

First run: Python 3.13.15, numpy 2.5.3, scikit-learn 1.9.1 (make_moons in Sprint 32). `requirements.txt` pins these versions.

Checked on 13 November 2026, in a fresh environment built from `requirements.txt`: Python 3.13.18 with the pinned versions. Every printed line matches the image.

A later version of a library may change the numbers (for example, numpy may change the random streams of `default_rng` between versions); the pinned versions reproduce the image.

## Notes

- Sprint 31 takes about 25 seconds (200 trainings of 5 000 steps), Sprint 32 about 30 seconds.

## Licence

The code in this folder is licensed under the [MIT License](../../../LICENSE-CODE). The images and texts of the series stay under CC BY-NC-SA 4.0 ([LICENSE](../../../LICENSE)).

[← Phase 10](../README.md)
