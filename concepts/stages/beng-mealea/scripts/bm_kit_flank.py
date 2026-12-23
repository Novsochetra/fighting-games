"""The open sides of a wall as whole stones, in solid pixels alone. Each stone reaches its own way in
over the wall's field and ends there in a dark joint, so the shade beside an edge is darker stones and
never a dark laid over them. A post one block wide is the outer halves of both its sides
(src/render/tiles/strip-rims.js), so the two are cut from one picture of stones as wide as the post."""
from dataclasses import dataclass

import numpy as np

from bm_kit_atlas import CELL, HALF
from bm_kit_heap_faces import planes
from bm_kit_heap_light import shaded
from bm_kit_heap_pack import Field
from bm_kit_matter import calmed

TALL = CELL * 2
JOINT = 0.2


@dataclass(frozen=True)
class Edge:
    """A stone of an edge: its `first` row, how `tall` it is, how far its two ends stand back from the
    air on the `left` and the `right`, and how `deep` it goes into a wall."""
    first: int
    tall: int
    left: int
    right: int
    deep: int
    angle: float = 0
    tone: float = 0


def stood(stones, make, seed, tall):
    random = np.random.default_rng(seed)
    field = Field((CELL * 3, tall))
    for stone in stones:
        # its last row is the joint under it
        wide, high = CELL - stone.left - stone.right, stone.tall - 1
        middle = stone.first + high // 2, CELL + stone.left + wide // 2
        field.put(make(wide + 0.4, high + 0.4, stone.angle, random), middle)

    return field


def cropped(picture):
    return picture[:, CELL:CELL * 2]


def ends_of(stones, tall):
    """Row by row, how far the stone there, or the dark between two, stands back on either side and how
    deep it goes in."""
    out = np.zeros((tall, 3), int)
    for stone, after in zip(stones, stones[1:] + stones[:1]):
        rows = np.arange(stone.first, stone.first + stone.tall) % tall
        out[rows] = stone.left, stone.right, stone.deep
        # the joint under a stone is as far in as the shier of the two it lies between
        out[rows[-1]] = max(stone.left, after.left) + 1, max(stone.right, after.right) + 1, min(stone.deep, after.deep)

    return out.T


def post(stones, make, spec, seed, tall=TALL):
    """The tones of a pillar of these stones, one on the other, turning from the light to its right."""
    field = stood(stones, make, seed, tall)
    tones = shaded(field, spec, seed + 1)
    tones = tones + np.where(field.labels >= 0, planes(field.labels, field.count, seed + 2) * spec.get('planes', 0.6), 0)
    solid, tones = cropped(field.labels), cropped(tones)
    own = np.array([stone.tone for stone in stones])[np.maximum(solid, 0)]
    turn = np.random.default_rng(seed + 3).integers(9, 13, len(stones))[np.maximum(solid, 0)]
    across = np.arange(CELL)[None]
    tones = tones + own - (across >= turn) * spec.get('turned', 0.8)

    left, right, _ = ends_of(stones, tall)
    between = (across >= left[:, None]) & (across < CELL - right[:, None])
    out = np.where(solid >= 0, tones, np.where(between, JOINT, np.nan))
    rim = ~np.isnan(out) & (np.isnan(np.roll(out, -1, 1)) | (across == CELL - 1))
    out[rim] = np.minimum(out[rim], 0.5)

    return calmed(out)


def reaching(tones, stones, which):
    """One side of a wall out of a post: its outer half as it is, each stone drawn on into the wall."""
    tall = len(tones)
    art = tones if which == 'l' else tones[:, ::-1]
    _, _, deep = ends_of(stones, tall)
    out = np.full_like(art, np.nan)
    out[:, :HALF] = art[:, :HALF]
    for row in range(tall):
        end = min(CELL - 1, int(deep[row]))
        out[row, HALF:end] = art[row, HALF - 1]
        is_stone = out[row, HALF] > 1
        out[row, end - 1] += (-1.1 if which == 'l' else 0.7) * is_stone
        out[row, end] = JOINT

    return out if which == 'l' else out[:, ::-1]


def flanks(stones, make, spec, seed):
    """Both sides over two cells each. The game takes the right one a cell further on than the left."""
    tones = post(stones, make, spec, seed)

    return dict(l=reaching(tones, stones, 'l'), r=np.roll(reaching(tones, stones, 'r'), CELL, 0))
