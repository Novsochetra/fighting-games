"""The inside of the gallery, painted once for the whole of its road: courses of squared blocks, bonded
at every opening by quoins and lintels, under slabs that take the pale light. Loads of jade and of warm
stone lie together; the wet runs down from the joints, and moss sits where a wall meets its floor."""
import numpy as np

from bm_kit_matter import calmed, noise
from bm_kit_pass_band import carve
from bm_kit_pass_bond import bond
from bm_kit_pass_faces import tones_of
from bm_kit_pass_ground import FIRST, SPECS, coursed, is_ground, soft_joints
from bm_kit_pass_slabs import laid_slabs
from bm_kit_pass_wear import blotted, corners_off, cracks, moss, patch_of, streaks
from bm_kit_pass_steps import is_step, step
from bm_kit_road_stones import Stones, coping, lintel, quoins

# great blocks and low packing courses by turns, greater than anything in the wall behind (bm_scene_pass_bond.py)
COURSES = (24, 13, 28, 18, 11, 22, 16, 25, 12, 27, 13, 29, 18)
LAID = dict(wides=(15, 58), split=0.24, deep=0.16, slipped=0.12)
KINDS = (0.42, 0.1, 0.16, 0.12, 0.08, 0.12)
FACE = dict(base=2.7, own=0.5, damp=0.8, patch=0.75, light=1.7, low=0.9, joint=0.1, tight=0.2, kinds=KINDS)
QUOIN = dict(FACE, base=3.5, own=0.3, damp=0.2, light=1.9, kinds=(0.6, 0.12, 0.16, 0.12, 0, 0))
# a riser stands a step darker than the slab on it, and evenly so, so the tread is what is seen
RISER = dict(FACE, base=3.3, own=0.25, damp=0.1, light=1.0, kinds=(0.5, 0.2, 0.15, 0.15, 0, 0))
LINTEL = dict(FACE, base=2.5, own=0.3, damp=0.2, light=1.8, low=1.1, kinds=(0.6, 0.12, 0.14, 0.14, 0, 0))
SLAB = dict(face=((0, 0.3, 0.36, 0.8, 1), (6.6, 5.7, 4.7, 4.4, 3.7)), own=0.35, rough=0.75, cracked=0.4, wide=(14, 45), tall=(6, 11), gap=2)
# as wide and as tall as this, one block would be a whole pier (parted)
WHOLE = (20, 15)
SLATE_ON, JADE_ON, SAND_ON = range(3)


def laid_stones(road, seed):
    """The road's masonry as names of stones."""
    random = np.random.default_rng(seed)
    size = road.width, len(road.solid) * 8
    stones = Stones(corners_off(bond(size, COURSES, LAID, seed), 0.07, seed + 1))
    tops = road.tops()
    for edge in road.undersides():
        over = [top.y for top in tops if top.y < edge.y and top.left < edge.right and top.right > edge.left]
        lintel(stones, edge, edge.y - max(over, default=0) - 12 * bool(over), random)

    for side in road.sides():
        top = side.top if side.under_roof else side.top + 10
        if side.foot - top > 6:
            quoins(stones, road, side, top, random)

    parted(stones, random)
    for edge in tops:
        if is_step(edge):
            step(stones, road, edge, random)
        else:
            coping(stones, edge, road.first, SLAB, random)

    coursed(road, stones, random)

    return stones


def parted(stones, random):
    """No pier is of one great block: each such is two of unequal width, their joint never over the last one's, and
    under the wider one a plug where its foot has gone."""
    hand = 0
    for name, (left, top, wide, tall) in stones.of('quoin'):
        if wide < WHOLE[0] or tall < WHOLE[1]:
            continue

        hand = 1 - hand
        near = int(random.integers(8, max(9, wide * 2 // 5)))
        joint = left + (near if hand else wide - near)
        stones.open((joint, top, 1, tall))
        stones.lay('quoin', (joint + 1, top, left + wide - joint - 1, tall))
        plug = int(random.integers(5, 8)), int(random.integers(4, 7))
        first = joint + 1 if hand else joint - plug[0]
        stones.open((first - 1, top + tall - plug[1] - 1, plug[0] + 2, plug[1] + 1))
        stones.lay('quoin', (first, top + tall - plug[1], *plug))


def specs(stones):
    """How each stone that is not of the plain wall is painted: those of the ground in the ground's own way."""
    rows = {name: np.flatnonzero((stones.labels == name).any(1)) for name in stones.kinds}
    above = dict(quoin=QUOIN, lintel=LINTEL, riser=RISER)

    return {name: (SPECS if is_ground(rows[name]) else above).get(kind, FACE) for name, kind in stones.kinds.items()}


def painted_tones(road, stones, plan, seed):
    labels = stones.labels
    tones = calmed(soft_joints(tones_of(labels, FACE, seed, others=specs(stones)), labels, stones))
    for i, box in enumerate(plan['bands']):
        # the ground lies in the gloom, where only a deep cut is seen
        carve(tones, labels, box, seed + i, **(dict(worn_flat=0, relief=1.35) if box[1] >= FIRST else {}))

    tones, _ = streaks(cracks(tones, labels, plan['cracks'], seed + 1), plan['streaks'], seed + 2)

    return laid_slabs(tones, labels, stones, SLAB, seed + 3)


def loads(stones, plan, seed):
    """Which ramp each pixel is on: whole stones, but for the jade, which has come through in blots. A
    quoin is always of the slate its arris is, as the atlas has only that one."""
    labels = stones.labels
    out = np.zeros(labels.shape, int)
    out[patch_of(labels, plan['jade']) & blotted(labels, seed)] = JADE_ON
    out[patch_of(labels, plan['sand'])] = SAND_ON
    out[np.isin(labels, [name for name, kind in stones.kinds.items() if kind in ('quoin', 'riser', 'sliver')])] = SLATE_ON

    return out


def wall(road, plan, seed):
    """Tones, the ramp each is on, and the moss, all in the road's own columns."""
    stones = laid_stones(road, seed)
    tones = painted_tones(road, stones, plan, seed + 10)

    return tones, loads(stones, plan, seed + 20), moss(stones.labels, plan['moss'], seed + 30)
