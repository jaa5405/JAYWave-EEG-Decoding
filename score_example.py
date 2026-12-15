"""Demonstrate equal-cell balanced accuracy with synthetic labels only."""
from statistics import mean
from math import isclose


def balanced_accuracy(rows):
    """Rows contain (true class, predicted class) pairs for one nonempty cell."""
    counts = {}
    hits = {}
    for truth, prediction in rows:
        counts[truth] = counts.get(truth, 0) + 1
        hits[truth] = hits.get(truth, 0) + int(truth == prediction)
    if not counts:
        raise ValueError("An empty cell has no defined recall")
    return mean(hits[k] / counts[k] for k in counts)


if __name__ == "__main__":
    # Each cell represents a different subject/session/context combination.
    cells = [[(0, 0), (1, 1), (2, 2)] * 4,
             [(0, 1), (1, 1)]]  # No true class 2 in this cell.
    scores = [balanced_accuracy(cell) for cell in cells]
    cell_mean = mean(scores)
    pooled = balanced_accuracy(row for cell in cells for row in cell)
    assert scores == [1.0, 0.5]
    assert isclose(cell_mean, 0.75)
    assert isclose(pooled, 14 / 15)
    print(f"Equal-cell BA {cell_mean:.2%} | Pooled BA {pooled:.2%}")
