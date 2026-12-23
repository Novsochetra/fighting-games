"""What one sees of the temple's outer gate from the raft: the end post of its wall, standing in the water
at the landing with a lamp in its niche, its left side in the sun, the wall broken off behind it, and the
gate's own fig, whose root comes over all of that and lets its hair down to the water."""
import numpy as np

from bm_inks import BARK, in_light
from bm_props_lines import grow
from bm_props_matter import blank, painted
from bm_scene_crossing_lamplight import cast, lamp, lamplit, pool
from bm_scene_crossing_old_road import lined
from bm_scene_crossing_parts import RAMPS, clear, lay, picture
from bm_scene_crossing_tower import FINE, greened
from bm_scene_crossing_wall import wall

# the post's middle on the gate's picture, the row its bud begins on, how deep it goes
POST, TOP, FOOT = 20, 92, 196
# its niche: first and last row, half its width
NICHE = (121, 138, 4)
# the lamp in it and the one beyond the wall's end: where they burn, how far they are seen on the stone
LAMPS = (((20, 134), 40), ((112, 124), 46))
BUD = ((1, 6.5), (2, 6), (3, 5.5), (4, 5.5), (5, 5), (5, 5), (4, 4.5), (3, 3), (6, 6.5), (7, 5.5), (7, 4.5), (6, 3))
CAPITAL = ((11, 6.5), (11, 5.5), (10, 3.5), (10, 6), (9, 5), (9, 3))
# the root from the fig's foot over the wall and down the post: (column, row)
ROOT = ((156, 58), (128, 62), (98, 70), (70, 82), (48, 98), (36, 116), (33, 140), (28, 166), (30, 196))
SECOND = ((112, 66), (86, 84), (66, 108), (56, 136), (50, 166), (44, 196))
OVER = ((62, 86), (42, 92), (22, 104), (8, 116), (5, 140), (8, 168), (3, 196))


def course(tones, row, middle, half, tone):
    """A level course of it: the sun on its left third, its own tone, shade down its right."""
    tones[row, middle - half:middle + half + 1] = tone
    tones[row, middle - half:middle - half // 2] = min(7, tone + 0.5)
    tones[row, middle + half // 3:middle + half + 1] = max(2, tone - 1.5)
    tones[row, middle - half] = min(7, tone + 1)


def post(tones):
    for i, (half, tone) in enumerate((*BUD, *CAPITAL)):
        course(tones, TOP + i, POST, half, tone)

    first = TOP + len(BUD) + len(CAPITAL)
    for row in range(first, FOOT):
        course(tones, row, POST, 8, 5)
        # a sunk panel runs down it between two fillets, its joints every eleven rows
        tones[row, POST - 6], tones[row, POST + 6] = 3.5, 2.5
        if (row - first) % 11 == 10:
            course(tones, row, POST, 8, 3)

    top, foot, half = NICHE
    for row in range(top - 3, foot + 2):
        tones[row, POST - half - 1:POST + half + 2] = 5.5
        tones[row, POST - half - 1] = 6.5

    for row in range(top, foot):
        round_ = half if row > top + 2 else half - (top + 3 - row)
        tones[row, POST - round_:POST + round_ + 1] = 2.5 if row < foot - 5 else 3.5


def hair(out, line, random):
    """The fine roots a great one lets down, some to the water and some not half way."""
    pixels = np.asarray(out).copy()
    solid = pixels[..., 3] > 0
    bark = in_light(BARK, 'moat')
    for x in range(line[0], line[1], 3):
        x += int(random.integers(0, 3))
        column = np.flatnonzero(solid[:, x])
        if not len(column) or random.uniform() < 0.35:
            continue

        top, long, drift = int(column[0]) + 5, int(random.integers(12, 46)), 0.0
        for down in range(long):
            drift += random.uniform(-0.18, 0.2)
            row, across = top + down, x + round(drift)
            if row < FOOT and 0 <= across < out.width:
                pixels[row, across] = (*bark[4 if down < long * 0.4 else 3], 255)
                if across + 1 < out.width and down < long * 0.7:
                    pixels[row, across + 1] = (*bark[1], 255)

    return picture(pixels[..., :3].astype(float), pixels[..., 3] > 0)


def rooted(size):
    roots = blank(*size)
    for number, (path, thick) in enumerate(((SECOND, (6, 3)), (ROOT, (10, 5)), (OVER, (6, 3)))):
        grow(roots, path, thick, 50 + number * 4, 'bark', press=False, base=0.54, swell=0.3)

    return painted(roots, 'moat')


def landmark(gate):
    """`gate` with all this before its left side."""
    random = np.random.default_rng(6)
    tones = np.full((gate.height, gate.width), np.nan)
    roots = rooted(gate.size)
    wall(tones, POST + 9, TOP + 22, FOOT, random)
    post(tones)
    cast(tones, roots)

    moss = greened(tones, 9, 0.42)
    rgb = FINE[np.clip((np.nan_to_num(tones) * 2).round().astype(int), 0, len(FINE) - 1)]
    rgb = np.where(np.isnan(moss)[..., None], rgb, RAMPS['moss'][np.nan_to_num(moss).astype(int)])
    rgb = lamplit(rgb, tones, [pool(tones.shape, *lamp_at) for lamp_at in LAMPS])

    stones = np.asarray(lined(picture(rgb, ~np.isnan(tones)))).copy()
    lamp(stones, POST, NICHE[1] - 1)
    out = lay(clear(*gate.size), picture(stones[..., :3].astype(float), stones[..., 3] > 0), 0, gate.height - 1)
    out.alpha_composite(hair(roots, (40, 118), random))

    whole = gate.copy()
    whole.alpha_composite(out)

    return whole
