# Research notes

[Back to JAYWave](../../README.md)

## E117 · Training and evaluation

The archived Sinc3 recipe used 1,521 source windows from P01, P02, P03, P06, P07 and P10, including later sessions from P10. Three CPU fits used seeds 42, 43 and 44, 50 epochs, Adam with a learning rate of 0.001 and subject-equal weighted cross-entropy.

| Evidence | Population | Cell-mean BA | What it establishes |
|---|---|---:|---|
| Official Sealed | Hidden evaluation | 60.00% | Observed score for submission `1049047` |
| Local Public replay | P04 and P09, 755 windows, 8 cells | 36.69% | All 755 archived decisions reproduced locally |

The populations differ. Subtracting these scores would not measure a model improvement. The server-side archive checksum remains unavailable.

## Selected experiments

Each comparison is local. The study IDs identify experiments in the project records. The summaries below describe the tested comparisons and their limitations.

| Study | Question and matched comparison | Evidence | Decision |
|---|---|---|---|
| E152 | Does a broader source pool help at fixed training size? Five vs nine participants. | P09/P10 S1, 381 windows. BA rose 1.59 points. P10 MI recall remained zero. | Stop expansion and inspect the errors. |
| E187 | Was MI narrowly missing first place? Reuse both E152 outputs. | On P10, MI ranked third in all 64 true MI windows under both models. | Examine the direction of separation. |
| E188 | Compare source and within-person directions in frozen Sinc features. | Same-person directions separated P10 MI pairs well using labels from a different run. | Keep as an offline diagnostic. |
| E189 | Could a fixed sign reversal restore ranking? | All eight P10 comparisons improved and all eight P09 comparisons worsened. | No general label-free rule established. |
| E184 | Compare external temporal-filter initialization with training from scratch. | P10, 577 windows, 6 cells. BA fell from 55.54% to 54.07%. | Stop the pilot. |
| E185 | Compare the learned spatial span with its orthogonal complement. | P03/P10, 766 windows. SUB recall gained 44.36 points while WORD lost 31.31 points. | Reject the class trade-off. |
| E186 | Add complementary spatial features to the latent representation. | Same 766 windows. BA reached 53.70% vs 55.10% for original E119. | Retain E119. |
| E191 | Compare Ridge probes before spatial filtering and at the final layer with the E125 head. | Six held-out participants, seeds 42/43. The original head led under both seeds. | Do not advance the early representation. |

## Reading the ranking figure

AUROC measures how well a score ranks examples of one class above another. A value of 0.5 indicates chance-level ranking. The chart spans the smallest and largest observed pairwise AUROCs for P10 across comparisons involving MI. These endpoints describe variation across comparisons. They are not confidence intervals.

The same-person analysis used labels from another run. It cannot serve as a label-free inference method. The data do not identify a physiological cause of the reversal.

## Evaluation contract

- Input shape `(1, 41, 480)` in µV. Labels are 0 = MI, 1 = SUB, 2 = WORD.
- Chronological batch size 1. Reset state per participant-session. No future windows, metadata or labels in prediction.
- Report BA separately for each evaluation population. Keep development, local Public replay, cross-session tests and official hidden evaluation distinct.

Official code · [Objective](https://github.com/neural-interfaces26/2026-competition/blob/main/tracks/bci_decoding/objective.py) · [Metrics](https://github.com/neural-interfaces26/2026-competition/blob/main/benchmark_utils/metrics.py) · [Streaming](https://github.com/neural-interfaces26/2026-competition/blob/main/benchmark_utils/streaming.py)
