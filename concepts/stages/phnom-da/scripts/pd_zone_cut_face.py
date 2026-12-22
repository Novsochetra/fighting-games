"""The yard's own front, laid before the flood from the camp's last pillar to the end wall, so the old
shaft under the plank cover is cut into rock and no slab of water stands between the yard and the
cave as he falls. It is the kit's own ground, shade and all, so it joins the road with no seam; it
starts under the cover's beam and the yard's gravel. Columns are offsets in the zone."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_fx_tools import wavy
from pd_hill_kit import picture_of
from pd_zone_cut_ground import HEIGHT, ground, over
from pd_zone_cut_stone import streaked

LEFT, RIGHT = 900, 1152
# where the camp's last pillar stands, and where the camp's own front reaches at the last level
PILLAR = 912
CAMP = 720
TOP = 160
# the cover's picture: its middle on the shaft, its walk line on row 6, and the rows its beam may take
COVER = (1080, 146, 'ride/cover.png')
UNDER_BEAM = 167
ROOT = [(58, 30, 22), (92, 54, 36), (126, 82, 54), (156, 108, 72)]
LIT = 1.22


def ragged_tops(left, right, seed):
    """The row each column starts on: lumps of stone between rows 162 and 168, under the beam at the
    cover."""
    lie = wavy((8, right - left), 24, 8, seed)[0] * 2.4 + wavy((8, right - left), 7, 8, seed + 1)[0] * 1.3
    steps = np.clip(np.round(165 + lie), 161, 169).astype(int)
    cover = slice(max(COVER[0] - 58 - left, 0), max(COVER[0] + 58 - left, 0))
    steps[cover] = np.maximum(steps[cover], UNDER_BEAM)

    return steps


def with_cover_pit(face):
    """The shaft's first rows, as the cover's picture has them, so the hole he falls through is the
    one that was there."""
    cover = np.asarray(Image.open(BACKDROPS / COVER[2]).convert('RGBA')).astype(float)
    left, top = COVER[0] - cover.shape[1] // 2 - LEFT, COVER[1] - TOP
    rows = slice(UNDER_BEAM - COVER[1], cover.shape[0])
    piece = cover[rows]
    place = face[top + rows.start:top + rows.start + piece.shape[0], left:left + piece.shape[1]]
    place[:] = over(place, piece)

    return face


def lit_edge(face, edge, seed):
    """Where the rock ends on the water to its left: a lit edge, broken stone by stone, that steps out
    into a foot toward the bottom of the screen; `edge` is its column at the top."""
    rng = np.random.default_rng(seed)
    jitter = np.repeat(rng.integers(0, 3, HEIGHT // 4 + 1), 4)
    for row in range(face.shape[0]):
        foot = max(0, row - 22) * 0.4
        cut = max(round(edge + jitter[row] - foot), 0)
        face[row, :cut, 3] = 0
        face[row, cut:cut + 2, :3] = face[row, cut:cut + 2, :3] * LIT + 12
        face[row, cut + 2, :3] *= 1.08

    return face


def shaped(left, right, edge, seed):
    """The ground between two columns from under the gravel down, ragged on top, lit on its left."""
    face = ground(left, right, TOP, HEIGHT)
    for i, start in enumerate(ragged_tops(left, right, seed)):
        first = start - TOP
        face[:first, i, 3] = 0
        face[first:first + 4, i, 3] *= (0.35, 0.55, 0.75, 0.9)

    return lit_edge(face, edge - left, seed + 2)


def root(face, start, foot, sway, seed, left=LEFT):
    """A root down the face from the yard's edge, two strands thinning out."""
    rng = np.random.default_rng(seed)
    x, y0 = start[0] - left + LEFT, start[1]
    for row in range(y0, foot):
        share = (row - y0) / (foot - y0)
        column = round(x + sway * np.sin(share * 3.1 + seed) + rng.normal(0, 0.3))
        wide = 2 if share < 0.6 else 1
        for step in range(wide):
            tone = ROOT[3 - step] if share < 0.8 else ROOT[1 + step]
            face[row - TOP, column - LEFT + step] = (*tone, 255)
        face[row - TOP, column - LEFT - 1, :3] *= 0.7

    return face


def yard_face():
    """`cut-yard-face`: from the camp's last pillar to the end wall, from under the yard's gravel down."""
    face = with_cover_pit(shaped(LEFT, RIGHT, PILLAR, 5))
    face = root(face, (996, 165), 204, 2.2, 3)
    face = root(face, (1142, 166), 196, 1.4, 4)
    picture = streaked(picture_of(face), [(x - LEFT, row - TOP, wide, tall) for x, row, wide, tall in ((960, 189, 10, 26), (1004, 170, 8, 22), (1128, 168, 9, 30))])

    return picture


def camp_face():
    """`cut-camp-face`: the camp's front under its hollows, laid over the flood only once it stands at
    its last level, so the fall shows no slab of water there either; it overlaps the yard's edge."""
    face = root(shaped(CAMP, PILLAR + 6, CAMP + 10, 9), (872, 164), 192, 1.6, 6, CAMP)

    return streaked(picture_of(face), [(840 - CAMP, 6, 9, 26), (884 - CAMP, 4, 12, 34)])
