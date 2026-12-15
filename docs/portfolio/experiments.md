# Study notes | From scalp recordings to a classifier

[Return to the project](../../README.md) · [Scoring example](../../score_example.py)

## Reading the recordings

The early exercises used NEMAR dataset `nm000290`. Across 10 participants and 14 participant-sessions, 84 task recordings yielded 2,655 examples. The continuous EEG came from EDF files. Event tables supplied cue times and task labels.

| Question | Early signal-processing exercise | Challenge-format model comparison |
|---|---|---|
| What is one example? | 0.5 to 2.5 seconds after a cue | A four-second EEG window |
| How is it represented? | 41 × 1,000 samples, 500 Hz, volts | 41 × 480 samples, 120 Hz, microvolts |
| Who is tested? | A familiar person in a different session | People excluded from training |

The change in sampling rate, units, window length and participant split makes the two exercises unsuitable for a direct score comparison.

### Checking the filter

A causal Butterworth band-pass filter operated on continuous recordings before the two-second windows were extracted. Welch's method estimated the frequency content using one-second segments with 50% overlap.

| Frequency band | Median change after filtering |
|---|---:|
| 8–13 Hz, integrated power | +0.002 dB |
| 13–30 Hz, integrated power | −0.050 dB |
| 49–51 Hz, mean power spectral density | −9.068 dB |

For each comparison, the change was calculated as 10 × log₁₀(filtered power / raw power) before taking the median. This check cannot establish whether filtering preserved every task-related signal.

## Comparing three ways to represent EEG

**Common spatial patterns (CSP) and linear discriminant analysis (LDA).** CSP combines signals from different electrodes to emphasize differences in variance between tasks. The baseline used eight components. LDA used the resulting features to choose a task.

**EEGNet.** This compact neural network learns filters over time and across channels. The early comparison used 1,521 training windows and 379 development windows, with four equally weighted evaluation cells. EEGNet trained for 20 epochs with seed 33. Repeated use of the development set limits how far the result generalizes.

**Learnable frequency filters.** The later Sinc model learned frequency band boundaries before spatial processing. The archived training recipe used six source participants, 1,521 windows, participant-weighted cross-entropy, Adam at 0.001 and 50 epochs for each of three seeds (42, 43 and 44).

## Investigating a missed task

The training-pool comparison held the number of training windows at 540 per fit. Two held-out participants supplied 381 windows across four evaluation cells. The experiment used seed 42. For one person, motor imagery recall stayed at zero. For the other, word association recall fell from 17.19% to 12.50%.

The [ranking chart](mi-ranking.svg) shows the minimum and maximum area under the receiver operating characteristic curve (AUROC) across pairwise comparisons of motor imagery against subtraction or word association for one participant. The ranges describe observed comparisons, not confidence intervals.

| Scoring rule | AUROC range |
|---|---:|
| Original classifier with weights held fixed | 0.122–0.405 |
| Rule learned from other participants | 0.195–0.469 |
| Rule learned from another labeled run of the same person | 0.861–0.986 |

Simply reversing the rule learned from other people helped one participant in all eight comparisons and hurt the other in all eight. This finding leaves the physiological cause unresolved.

## Which model features transferred best?

A separate analysis held the network weights fixed and trained linear classifiers on features from two points in the network. Each random seed used the same 1,521 evaluation windows from six held-out participants across 16 cells.

| Feature source | Seed 42 | Seed 43 |
|---|---:|---:|
| Before spatial filtering | 41.11% | 39.83% |
| Final representation | 54.62% | 53.14% |
| Original classifier | 55.43% | 55.29% |

The original classifier led in both runs. Earlier features did not offer a better general-purpose replacement in this comparison.

<details>
<summary>Other approaches that did not carry forward</summary>

- **Starting from filters learned on another dataset.** On 577 matched windows from one person, balanced accuracy fell from 55.54% to 54.07%.
- **Exploring spatial information discarded by the model.** On 766 windows from two participants, subtraction recall gained 44.36 percentage points while word association recall lost 31.31 points.
- **Combining that information with the final features.** On the same 766 windows, the combined model reached 53.70% balanced accuracy against 55.10% for the original model.

These were exploratory tests on previously studied participants. Each result belongs to its own comparison.

</details>

## What the evaluation measures

For each participant, session and recording context, balanced accuracy averages recall over the tasks present. The final score gives each such group equal weight. The [Python example](../../score_example.py) illustrates this calculation with synthetic labels.

During streaming evaluation, the model receives one EEG window at a time in chronological order. It starts each participant-session with fresh state and has no access to future windows, participant metadata or correct labels.

| Evaluation | Result | Interpretation |
|---|---:|---|
| Local replay on public data | 36.69% | Reproduced all 755 archived predictions across eight cells |
| Official hidden evaluation, 12 November 2026 | 60.00% | Recorded score for submission `1049047` |

The two populations differ. The exact archive and weights submitted to the server could not be independently verified. The public portfolio includes aggregate results and an illustrative scoring script. It contains no raw EEG or trained weights.

Official code · [Objective](https://github.com/neural-interfaces26/2026-competition/blob/main/tracks/bci_decoding/objective.py) · [Metrics](https://github.com/neural-interfaces26/2026-competition/blob/main/benchmark_utils/metrics.py) · [Streaming](https://github.com/neural-interfaces26/2026-competition/blob/main/benchmark_utils/streaming.py)
