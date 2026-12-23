"""Her hair as chains of short links that bend and never stretch: a pose is where a chain starts, how
long it is and which way each link points, so between two poses it swings, its tip last, and a wave
can run down it."""
from dataclasses import dataclass, replace
from functools import lru_cache

import numpy as np

from bm_ap_curve import smooth
from bm_ap_heads import HEADS, spec_of
from bm_ap_poses import PAINTED
from bm_ap_poses_blow import BLOW
from bm_ap_poses_dive import DIVE
from bm_ap_poses_lash import LASH
from bm_ap_poses_own import OWN
from bm_ap_poses_whip import WHIP
from bm_ap_tilt import turned

POSES = {**PAINTED, **OWN, **DIVE, **BLOW, **WHIP, **LASH}
LINKS = 14
ALONG = np.arange(LINKS) / (LINKS - 1)


@dataclass(frozen=True)
class Chain:
    root: np.ndarray
    length: float
    ways: np.ndarray
    drag: tuple = (0, 0)

    def points(self):
        steps = np.column_stack([np.cos(self.ways), np.sin(self.ways)]) * self.length / LINKS
        behind = np.linspace(0, 1, LINKS + 1)[:, None] * self.drag

        return self.root + behind + np.concatenate([[(0, 0)], np.cumsum(steps, axis=0)])


def chain(points, cut):
    curve = smooth(points)
    lengths = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(curve, axis=0).T))])
    at = np.linspace(0, lengths[-1], LINKS + 1)
    even = np.column_stack([np.interp(at, lengths, curve[:, side]) for side in (0, 1)])
    steps = np.diff(even, axis=0)
    ways = np.unwrap(np.arctan2(steps[:, 1], steps[:, 0]))
    turns = np.floor((ways[0] - np.radians(cut)) / (2 * np.pi))

    return Chain(even[0], lengths[-1], ways - turns * 2 * np.pi)


@lru_cache
def pose(name):
    """Every lock of a painted pose, measured from the middle of her face."""
    spec = POSES[name]
    middle = np.array(spec.get('middle', HEADS[spec['head']]['middle']))
    locks = {**spec['back'], **spec['front']}

    return {lock: chain((np.array(points) - middle) * spec['grow'], spec['cut']) for lock, points in locks.items()}


def eased(share):
    share = np.clip(share, 0, 1)

    return share * share * (3 - 2 * share)


def root_of(start, end, share, one, other, head):
    """A lock grows from the head that is shown, so it leaves the place it has there."""
    fits = [POSES[name]['head'] == spec_of(head).get('like', head) for name in (one, other)]
    if fits[0] != fits[1]:
        return start.root if fits[0] else end.root

    return start.root + (end.root - start.root) * share


def between(one, other, share, head, lag=0.6):
    """Each lock on its way from one pose to the next: its root leads, its tip comes last."""
    out = {}
    for name, start in pose(one).items():
        end = pose(other)[name]
        turned = eased(share * (1 + lag) - lag * ALONG)
        moved = eased(share * (1 + lag))
        out[name] = Chain(root_of(start, end, moved, one, other, head),
                          start.length + (end.length - start.length) * eased(share),
                          start.ways + (end.ways - start.ways) * turned)

    return out


@dataclass(frozen=True)
class Wave:
    """A wave that runs down her hair and is back where it began as `turn` goes from 0 to 1: how `tall` it
    is at a tip, how many `waves` a lock holds, how far `apart` in it two broad locks are, `below` which
    part of a lock it begins, and what share of it the locks `under` her chin take."""

    turn: float = 0
    tall: float = 0.13
    waves: float = 0.8
    apart: float = 0.12
    below: float = 0
    under: float = 1


# the order the wave comes to them: the locks of one broad lock swing almost as one
CALLED = {'b2': 0, 'b3': 0.1, 'b4': 0.7, 'f2': 0.8, 'f1': 1.3, 'b9': 1.4, 'f3': 2, 'f4': 3, 'f5': 3.6,
          'b8': 3.7, 'b7': 4.3, 'b6': 4.4, 'b5': 5, 'b1': 5.2}
UNDER_CHIN = ('f4', 'f5', 'b8', 'b7', 'b6', 'b5', 'b1')


def waved(hair, wave):
    """Each broad lock is a little behind the one before, and it swings most at its tip."""
    down = np.clip((ALONG - wave.below) / (1 - wave.below), 0, 1)
    out = {}
    for name, lock in hair.items():
        phase = 2 * np.pi * (wave.turn - wave.waves * down - wave.apart * CALLED[name])
        tall = wave.tall * (wave.under if name in UNDER_CHIN else 1)
        out[name] = Chain(lock.root, lock.length, lock.ways + tall * down**0.8 * np.sin(phase))

    return out


def bent(hair, by, all_of_it=0):
    """The hair leaning over by so many degrees at its tips, or the `all_of_it` past its roots."""
    way = np.radians(by * ALONG + all_of_it * np.minimum(ALONG * 4, 1))

    return {name: Chain(lock.root, lock.length, lock.ways + way) for name, lock in hair.items()}


def dragged(hair, by):
    """Its tips so far from where they would hang: her head has moved, and they come after."""
    return {name: replace(lock, drag=by) for name, lock in hair.items()}


def tipped(hair, degrees):
    """The roots go with her head as it tips to one side, and the locks hang down from there as ever."""
    return {name: replace(lock, root=turned(lock.root, degrees)) for name, lock in hair.items()}


def stretched(hair, by):
    return {name: Chain(lock.root, lock.length * by, lock.ways) for name, lock in hair.items()}
