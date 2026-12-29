"""Connected pieces of a mask, 8 ways, numbered from 1: by whole runs of a row, as a picture the length of a
road takes minutes pixel by pixel."""
import numpy as np


def runs_of(line):
    padded = np.concatenate([[False], line, [False]]).astype(int)
    steps = np.diff(padded)

    return list(zip(np.nonzero(steps == 1)[0], np.nonzero(steps == -1)[0]))


def root_of(parents, one):
    while parents[one] != one:
        parents[one] = parents[parents[one]]
        one = parents[one]

    return one


def join_runs(parents, above, below):
    i = j = 0
    while i < len(above) and j < len(below):
        (start, end, one), (left, right, other) = above[i], below[j]
        if start <= right and left <= end:
            parents[root_of(parents, one)] = root_of(parents, other)
        if end < right:
            i += 1
        else:
            j += 1


def labels_of(mask):
    parents, rows = [0], []
    for line in mask:
        row = []
        for start, end in runs_of(line):
            row.append((start, end, len(parents)))
            parents.append(len(parents))
        if rows:
            join_runs(parents, rows[-1], row)
        rows.append(row)

    roots = np.array([root_of(parents, one) for one in range(len(parents))])
    numbers = np.unique(roots, return_inverse=True)[1]
    labels = np.zeros(mask.shape, int)
    for y, row in enumerate(rows):
        for start, end, one in row:
            labels[y, start:end] = numbers[one]

    return labels, int(numbers.max())
