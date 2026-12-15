# JAYWave | Learning to read EEG across people

My background is in stretchable electrodes. In this project, I wanted to understand what happens after an electrode records a signal. **Can a model tell what someone is doing from four seconds of brain activity, even if it has never seen that person before?**

I studied three tasks in the [Neural Interfaces 2026 challenge](https://github.com/neural-interfaces26/2026-competition) — imagining a movement, subtracting numbers mentally and thinking of related words. The hardest part was figuring out why a model could improve on average and still miss every imagined movement for one person.

[Signal processing and model notes](docs/portfolio/experiments.md) · [Runnable scoring example](score_example.py)

## 1. How does a continuous recording become a training example?

I started with two files. One held the electrical signals recorded at the scalp. The other listed the times when participants were asked to begin a task. Matching those timestamps let me find the part of the recording associated with each instruction.

In the first exercise, I skipped half a second after each cue and took the next two seconds. At 500 samples per second, that gave me **1,000 values per channel**. With 41 channels, each example was a 41 × 1,000 array.

I then checked what a 1–40 Hz filter changed. Power near 50 Hz fell substantially, while the median change in the 8–13 Hz band was close to zero. That answered a signal-processing question. I still needed a separate test to find out whether a classifier could recognize the tasks.

## 2. What changes when the model meets a new person?

My first evaluation asked whether a model could recognize a familiar participant in another recording session. The challenge raised a harder question. What if the participant had never appeared in training?

For that comparison I used the challenge input format — four seconds at 120 Hz, or **41 × 480 values**. I studied two ways of turning the same signals into a prediction.

| Approach | What I learned to look for | Local balanced accuracy |
|---|---|---:|
| CSP + LDA | Which combinations of electrodes show different amounts of signal variation across tasks? | 32.68% |
| EEGNet | Can a small neural network learn patterns over time and across electrodes together? | 40.87% |

Both models were evaluated on the same 379 windows from people held out of training. EEGNet scored higher on this development set. I wanted to know which tasks it got right and whether the result held across people.

## 3. What did the average hide?

In a later experiment with a different model, the number of training participants increased from five to nine. The total number of training examples stayed fixed.

| On the same 381 evaluation windows | 5 training participants | 9 training participants |
|---|---:|---:|
| Average balanced accuracy | 41.38% | 42.97% |
| Imagined movements recognized for one participant | **0 of 64** | **0 of 64** |

I checked whether the correct answer had narrowly missed first place. **Both models ranked it last on all 64 trials.** That changed my next question. Could the model's internal features still distinguish imagined movement from the other tasks?

## 4. Could the same features support a better decision?

I compared two ways of reading the same features. One used examples from other people. The other used a separate recording from the same person, with the correct answers available.

![For one participant, motor imagery ranking ranged from 0.195 to 0.469 using other people and from 0.861 to 0.986 using a labeled recording from the same person.](docs/portfolio/mi-ranking.svg)

The chart measures how often a movement trial ranks ahead of a trial from another task. A score of 0.5 means chance-level ranking. For this participant, the features separated the tasks much better once the analysis had access to that person's labeled examples.

That gave me a way to investigate the failure. It also exposed a practical limit. A new user might have no labeled recordings available. **How could a system tell when its decision rule is unreliable for a new person?** That's the question I'd take into a follow-up study.

## Try the scoring example

Run `python score_example.py` with Python 3.9 or newer. The script uses synthetic predictions and the Python standard library.

The same predictions score **93.33%** when pooled and **75.00%** when two recording conditions get equal weight. The larger recording contains only correct predictions. Pooling gives it more influence and makes the mistakes in the smaller recording easy to overlook.

## Project context

The official hidden evaluation recorded **60.00% balanced accuracy**. It used a separate population, so the local results above cannot be read as steps toward that score. [Evaluation details, additional experiments and limitations](docs/portfolio/experiments.md)
