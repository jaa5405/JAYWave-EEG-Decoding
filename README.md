# JAYWave · Cross-subject EEG decoding

**Neural Interfaces 2026 · Track 2** &nbsp; | &nbsp; [Research notes](docs/portfolio/experiments.md) · [Scoring example](score_example.py) · [Competition](https://github.com/neural-interfaces26/2026-competition)

Can a brain–computer interface recognize a mental task in someone it has never seen before? JAYWave studies how EEG classifiers behave when they encounter a new person, with a focus on failures that an average score can hide.

> **Official Sealed balanced accuracy · 60.00%**
> Codabench submission `1049047`, 12 November 2026. The project associates this score with E117. The original server archive and checkpoint identity remain unverified.

## From EEG to a prediction

A model receives a four-second window of scalp EEG and predicts one of three mental tasks. Windows arrive in chronological order. Each participant-session starts with fresh model state.

```mermaid
flowchart LR
    A["41 EEG channels at 120 Hz"] --> B["One window of 480 samples per channel"]
    B --> C["EEG classifier"]
    C --> D["Motor imagery · MI"]
    C --> E["Mental subtraction · SUB"]
    C --> F["Word association · WORD"]
```

The classifier sees EEG alone. The evaluator averages recall over the classes present in each participant × session × context cell, then gives each cell equal weight. This is **cell-mean balanced accuracy (BA)**.

### Model design

The E117 reference uses Sinc-based temporal filtering to learn frequency bands, followed by spatial processing and a three-class readout. A later study used separate frozen E125 encoders to test where task information transferred best. [Training and evaluation details](docs/portfolio/experiments.md)

## When a better average hides a failure

In a local pilot, expanding the training pool from five to nine people improved BA by **1.59 percentage points**. Both models still ranked motor imagery last on **all 64 motor imagery trials** from one held-out participant, P10.

| Matched comparison | 5 training participants | 9 training participants |
|---|---:|---:|
| Cell-mean BA | 41.38% | 42.97% |
| P10 motor imagery recall | 0% | 0% |
| P09 word association recall | 17.19% | 12.50% |

The pilot used 381 matched windows from P09 and P10, session 1, four cells and seed 42. Both arms used 540 training windows per fit.

### Was the information still in the features?

For P10, a scoring direction learned from another labeled run of the same person separated motor imagery from the other tasks much better than a direction learned from other participants.

![P10 pairwise AUROC ranges. Frozen classifier 0.122–0.405, other participants 0.195–0.469, same person with labels 0.861–0.986.](docs/portfolio/mi-ranking.svg)

This diagnostic required labels unavailable during prediction. Reversing the direction learned from other people helped P10 but hurt P09. A reliable way to choose the direction from EEG alone remains an open question.

### Would earlier features transfer better?

Across six held-out participants, the original E125 classifier outperformed both linear probes under two training seeds. The comparison used **1,521 matched windows and 16 cells per seed**.

| E191 · Local cell-mean BA | Seed 42 | Seed 43 |
|---|---:|---:|
| Before spatial filtering | 41.11% | 39.83% |
| Final representation | 54.62% | 53.14% |
| Original classifier | **55.43%** | **55.29%** |

These exploratory studies reuse local participants. They establish no improvement over the official Sealed result.

## Try the evaluation metric

Run `python score_example.py` with Python 3.9 or newer. The [standalone example](score_example.py) uses synthetic labels to show why equally weighting cells can change the result. It includes a cell with an absent class.

[Research notes](docs/portfolio/experiments.md) cover the training recipe, replay checks and negative findings. This portfolio reports aggregate results. It contains no recordings, model weights or submission archives. The scoring example illustrates the evaluation principle and does not reproduce the competition run.
