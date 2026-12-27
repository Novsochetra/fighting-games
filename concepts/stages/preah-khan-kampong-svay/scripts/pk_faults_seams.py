"""Ruled uprights longer than a course of stones: what two pictures laid side by side leave where they do not match."""
import numpy as np

from pk_faults_lib import box_sum, runs_of
from pk_faults_picture import STEP, ended_joints

COURSES = 24
GRID = 16
PLAIN = 36


def _shares(picture):
    """for each upright of 24 px: how much of it is an edge, how hard beside its neighbours, how often its light side
    changes, and how much of it is an outline on one side"""
    def mean_of(values):
        return box_sum(values, 1, COURSES) / COURSES

    apart = np.where(picture.both, picture.apart, 0)
    step = np.diff(picture.light, axis=1)
    hard = mean_of(np.minimum(apart, 90))
    beside = [np.roll(hard, 1, 1) + np.roll(hard, 2, 1), np.roll(hard, -1, 1) + np.roll(hard, -2, 1)]
    changing = np.minimum(mean_of((step > 8) & picture.both), mean_of((step < -8) & picture.both))
    whole = mean_of(picture.both) > 0.95
    lined = mean_of(picture.dark)
    sharp = hard / np.maximum(np.maximum(*beside) / 2, 4)
    return mean_of(apart >= STEP) * whole, sharp, changing, np.maximum(lined[:, :-1], lined[:, 1:])


def long_cuts(picture, left, ends):
    """a stone's own side is straight for one course, 14 px at most; what is straight for two was cut. It is looked
    for harder where tiles meet and at `ends`, where a picture of the dressing starts or stops"""
    edge, sharp, changing, lined = _shares(picture)
    columns = np.arange(edge.shape[1]) + 1
    on_grid = (columns + left) % GRID == 0
    likely = on_grid | np.isin(columns, list(ends))
    hits = (edge >= 0.9) & (sharp >= 1.5) & (likely | ((sharp >= 1.7) & (changing >= 0.15) & (lined <= 0.5)))
    found = []
    for x in np.flatnonzero(hits.any(axis=0)):
        for top, last in runs_of(hits[:, x]):
            rows = slice(int(top), int(last) - 1 + COURSES)
            joints = ended_joints(picture.dark, int(x), rows)
            what = f'straight cut through more than one course, {joints} joints end on it'
            what += f', on the {GRID} px grid' if on_grid[x] else ''
            score = min(90, 2 * (rows.stop - rows.start) - 34 + 9 * joints)
            box = (int(x), rows.start, int(x) + 2, rows.stop)
            if joints and score >= PLAIN:
                found.append({'kind': 'cut', 'box': box, 'score': score, 'what': what})
    return found
