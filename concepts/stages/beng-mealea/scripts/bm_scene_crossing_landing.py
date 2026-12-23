"""The moat where it goes in under the two landings: the lake's own water, not a floor of another colour.
Every pile stands in it at its own depth, a torn ring of foam round it and its own colour broken up on
the ripples under that; the boards' shade thins out over the open water. In frames, so none of it stands
still beside a lake that moves."""
import numpy as np

from bm_art import shrunk, snapped
from bm_glow import threshold
from bm_kit_matter import noise
from bm_scene_crossing_lake import SWELL, lake, swell
from bm_scene_crossing_pads import island
from bm_scene_crossing_parts import WATERS, lay, parts_of, picture, recast

FRAMES = 3
# the rows of the screen both pictures take up, and where on it the lake's two strips begin (boats.js)
TOP, FOOT, LAKE_TOP, SWELL_TOP = 176, 217, 186, 196
ROWS = np.arange(TOP, FOOT)[:, None]
# under this row there is water, under the boards of a landing, whose shade lies on it so many rows deep
BOARDS, SHADE = 191, 9
# (first column, the row it goes into the water on), nearer the viewer the lower; how broad a pile is
# (from the third on another water of the road's is over them, from row 196)
FAR_PILES, NEAR_PILES, PILE = ((22, 203), (51, 198), (80, 197), (103, 195)), ((28, 199), (54, 204)), 8
TIMBER = np.array(((226, 164, 58), (196, 134, 50), (128, 84, 44)), float)
FAR_WIDE, QUAY = 172, 157
NEAR_WIDE, LAKE_FROM = 92, 64


def water(wide, phase):
    """What the game lays there: the lake, and over it its near swell, seen through."""
    rgb, solid = parts_of(lake())
    columns = (np.arange(wide) + phase) % rgb.shape[1]
    down = np.clip(ROWS[:, 0] - LAKE_TOP, 0, None)
    out = np.where(solid[down][:, columns][..., None], rgb[down][:, columns], WATERS[3]).astype(float)
    front = np.asarray(swell()).astype(float)
    near = np.flatnonzero((ROWS[:, 0] >= SWELL_TOP) & (ROWS[:, 0] < SWELL_TOP + SWELL[1]))
    piece = front[ROWS[near, 0] - SWELL_TOP][:, columns % SWELL[0]]
    share = piece[..., 3:] / 255
    out[near] = out[near] * (1 - share) + piece[..., :3] * share

    return out


def shaded(rgb, cover):
    """The boards' shade: whole right under them, dithered away further down. `cover` is how much of it
    there is at every column."""
    deep = np.clip(1.2 - (ROWS - BOARDS) / SHADE, 0, 1) * cover[None]
    dark = threshold(*rgb.shape[:2]) < deep
    rgb[dark] = rgb[dark] * 0.62 + np.asarray(WATERS[0], float) * 0.2


def twinkling(rgb, frame, seed):
    """Level strokes of light, a third of them out on each frame."""
    random = np.random.default_rng(seed)
    for number in range(rgb.shape[1] // 7):
        row, x = int(random.integers(BOARDS + 5 - TOP, len(rgb))), int(random.integers(0, rgb.shape[1] - 6))
        long, tone = int(random.integers(4, 15)), int(random.choice((4, 4, 5, 6)))
        if (number + frame) % 3:
            rgb[row, x + frame % 2:x + long - number % 2] = WATERS[tone]


def pile(rgb, solid, spot, frame):
    x, row = spot[0], spot[1] - TOP
    solid[:row + 1, x:x + PILE] = False
    for down in range(1, min(12, len(rgb) - row)):
        slip = round(1.5 * np.sin(down * 1.3 + x + frame * 2.1))
        for across in range(PILE):
            if (across * 3 + down * down * 5 + x + frame * 4) % 13 > down * 1.05:
                at = np.clip(x + across + slip, 0, rgb.shape[1] - 1)
                rgb[row + down, at] = rgb[row + down, at] * 0.42 + TIMBER[0 if across < 2 else 1 if across < 6 else 2] * 0.58

        # its shade, away from the sun
        if down < 6:
            rgb[row + down, x + PILE + down // 2:x + PILE + 7 - down // 2] *= 0.8

    for start, end, down, tone in ((-3, 1, 0, 6), (PILE - 1, PILE + 3, 0, 6), (-1, 4, 1, 7), (5, PILE + 1, 1, 7), (-6, -2, 2, 5), (PILE + 1, PILE + 7, 2, 5), (0, 6, 4, 5)):
        sway = (frame + start) % 2 if down > 1 else 0
        rgb[row + down, max(0, x + start + sway):x + end + sway], solid[row + down, max(0, x + start + sway):x + end + sway] = WATERS[tone], True


def torn(wide, whole, seed):
    """The water's cover, 0 to 1 at every column of `whole`, as level streaks."""
    return noise((wide, len(ROWS)), (15, 1.6), seed) * 0.5 + 0.5 < whole


def plank(rgb, x, row, long):
    """A board that has come off, afloat."""
    row -= TOP
    for across in range(long):
        dip = across > long * 0.6
        rgb[row + dip, x + across] = TIMBER[0 if across % 9 else 2]
        rgb[row + 1 + dip, x + across] = TIMBER[1 if across % 9 else 2] * 0.8
        rgb[row + 2 + dip, x + across] = WATERS[7 if across % 5 < 3 else 1]


def under_landing():
    """Under the far one, from open water to the quay, where it goes dark and laps the stones."""
    column = np.arange(FAR_WIDE)
    ragged = QUAY + 4 + noise((FAR_WIDE, len(ROWS)), (12, 5), 41) * 7 + (ROWS - LAKE_TOP) * 0.3
    begins = np.where(ROWS < BOARDS + 12, np.clip((column - 17) / 3, 0, 1.02)[None], np.clip(column / 26, 0, 1.02)[None])
    frames = []
    for frame in range(FRAMES):
        rgb = water(FAR_WIDE, 100)
        twinkling(rgb, frame, 31)
        shaded(rgb, np.clip((column - 16) / 20, 0, 1))
        close = np.clip((column - QUAY + 30 + noise((FAR_WIDE, len(ROWS)), (9, 1.5), 44) * 13) / 30, 0, 1)
        rgb = rgb * (1 - np.round(close * 3)[..., None] / 3 * 0.55)
        solid = (ROWS >= BOARDS) & torn(FAR_WIDE, begins, 35) & (column[None] < ragged)
        plank(rgb, 60, 207, 19)
        for spot in FAR_PILES:
            pile(rgb, solid, spot, frame)

        out = island(picture(rgb, solid), (112, 205 - TOP, 146, 211 - TOP), 8, (4, 7), (0.0, 0.0), 2)
        reed = shrunk(recast(snapped('moat-front').crop((160, 42, 210, 96)), 10, 230, (0, 4), (0, 4), 'leaf', 6), height=18)
        frames.append(lay(out, reed, QUAY - 12, 203 - TOP))

    return frames


def head():
    """Under the near one: it takes the place of the causeway's bluer water clump by clump, and goes over
    into the open lake as raggedly."""
    column = np.arange(NEAR_WIDE)
    ends = np.where(ROWS < 205, LAKE_FROM + 1 - column[None], np.clip((NEAR_WIDE - column[None]) / 26, 0, 1.02))
    begins = np.minimum(np.clip(column / 30, 0, 1)[None] * 1.02, ends)
    frames = []
    for frame in range(FRAMES):
        rgb = water(NEAR_WIDE, 20)
        twinkling(rgb, frame, 53)
        shaded(rgb, np.clip((LAKE_FROM + 6 - column) / 22, 0, 1))
        solid = (ROWS >= BOARDS + 1) & torn(NEAR_WIDE, begins, 57)
        for spot in NEAR_PILES:
            pile(rgb, solid, spot, frame)

        frames.append(picture(rgb, solid))

    return frames
