"""The Fig Ruin's last floor, as the ride draws it from its first crack on (`breaks` of figFall):

    fall-floor-0..4     the paving over the cellar in five pieces, no two alike, its broken vault under each
    fall-hole           the two ends of it that stay, and the wall that was behind it
    fall-puff-0..4      what sifts up out of a crack: a small ragged puff, thinner as it rises

It is the paving of the zone's own kit where it lies, in the light of the niche over it, so nothing changes
colour as it breaks. What is under it is the zone's own cellar (`sp_zone_fig_hole.py`).

    python3 sp_zone_fig_floor.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice
from sp_lamp_glow import SIFT, lit
from sp_zone_fig_draw import CLAY, MORTAR, blank, brick, dot, looked, only_looking, root

BACK = 'backdrops/sambor-prei-kuk'
# the hole's left side and the walk line in the zone, and how many rows over the line its picture starts
LEFT, FLOOR, OVER = 956, 168, 8
WIDE, HIGH = 96, 52
# where the kit's pictures lie on the zone: a column and a row of each at the zone's own (0, 0)
MAT_X, MAT_ROW = -660, 13 - (FLOOR - 3)
FILL_X, FILL_ROW = 340, 24
# the wall from over the walk line down into the cellar, as the zone's own shade leaves its brick:
# (row, how much of its own colour is kept, what is laid on it)
WALL = [(0, 0.48, (32, 45, 55)), (5, 0.48, (32, 45, 55)), (17, 0.18, (21, 33, 42)), (26, 0.14, (25, 41, 59)), (56, 0.2, (25, 42, 56))]
BEHIND = 28
# the lamp in the niche: x, row, reach, the row of its floor
NICHE, STRONG = (999.2, 136, 40, 168), 0.74
# and the day that comes down through the cracks into the cellar
DAY, BRIGHT = (1007.2, 209, 40, 224), 0.82
SHADE = np.array((30, 46, 56), float)
# where the paving is broken, and how far each break leans over its nine rows
CUTS = [(11, -3), (21, 4), (44, -4), (52, 3), (72, -5), (84, 3)]
PIECES = len(CUTS) - 1
# the two lips that stay are broken stone by stone: how far each step is in or out, and how many rows it stands
LIPS = {0: [(0, 9), (-3, 3), (2, 2), (-1, 3), (3, 3), (0, 99)], len(CUTS) - 1: [(1, 10), (4, 2), (-1, 3), (3, 3), (-3, 2), (0, 99)]}
# the vault's bricks under each piece: (from its left cut, rows under the line, width, height)
VAULT = [
    [(-1, 10, 6, 4), (6, 10, 6, 4), (1, 15, 7, 4)],
    [(5, 10, 6, 4), (12, 10, 7, 4), (3, 15, 7, 4), (11, 15, 7, 4), (6, 20, 7, 3)],
    [(-2, 10, 9, 4), (0, 15, 5, 3)],
    [(4, 10, 5, 4), (10, 10, 6, 4), (6, 15, 8, 4), (9, 20, 5, 3)],
    [(-3, 10, 7, 4), (5, 10, 8, 3), (0, 15, 6, 3)],
]


def kit(name):
    return np.asarray(Image.open(art.GAME / BACK / f'{name}-sp-fig.png').convert('RGBA'))


def paving():
    """the strip of it over the cellar, from three rows of blades over the line to its ragged hem"""
    strip = kit('top')[13:27, LEFT + MAT_X:LEFT + MAT_X + WIDE].copy()
    strip[strip[..., 3] < 255] = 0
    out = blank(WIDE, HIGH)
    out[OVER - 3:OVER - 3 + len(strip)] = strip

    return lit(out, LEFT, FLOOR - OVER, NICHE, STRONG)


def cuts():
    """for every row the columns it is broken at: each break goes down in steps, no two alike"""
    rng = dice('fall-floor-cuts')
    out = np.zeros((HIGH, len(CUTS)), int)
    for i, (at, lean) in enumerate(CUTS):
        row = 0
        while row < HIGH:
            run = int(rng.integers(1, 4))
            leant = lean * np.clip((row - OVER) / 9, 0, 1)
            out[row:row + run, i] = at + round(leant + rng.uniform(-1.4, 1.4))
            row += run

    for i, steps in LIPS.items():
        row = 0
        for step, tall in steps:
            leant = CUTS[i][1] * np.clip((np.arange(row, min(HIGH, row + tall)) - OVER) / 9, 0, 1)
            out[row:row + tall, i] = CUTS[i][0] + np.round(leant) + step
            row += tall

    return out


def broken_edges(values):
    """a break's own light: the edge that looks up at the sun is pale, the far one is in shade"""
    solid = values[..., 3] > 0
    rows = np.arange(HIGH)[:, None]
    low = rows < OVER + 9
    near, far = (solid & ~np.roll(solid, step, axis=1) & low for step in (1, -1))
    values[near, :3] = np.minimum(255, values[near, :3] * 1.12 + 10)
    values[far, :3] = values[far, :3] * 0.42 + SHADE * 0.4

    return values


def vaulted(index, left):
    rng = dice(f'fall-floor-{index}')
    under = blank(WIDE, HIGH)
    for x, down, wide, high in VAULT[index]:
        brick(under, (left + x, OVER + down, wide, high), rng, CLAY, chipped=0.8)

    if index == 3:
        root(under, [(left + 5, OVER + 8, 1.8), (left + 3, OVER + 18, 1.5), (left + 6, OVER + 29, 1.1), (left + 4, OVER + 39, 0.6)], rng)
        root(under, [(left + 11, OVER + 9, 1.3), (left + 13, OVER + 18, 1), (left + 11, OVER + 26, 0.6)], rng)

    if index == 1:
        root(under, [(left + 13, OVER + 9, 1.2), (left + 14, OVER + 16, 0.9), (left + 12, OVER + 23, 0.6)], rng)

    down = np.clip((np.arange(HIGH) - OVER - 8) / 24, 0, 1)[:, None, None]
    keep = 0.6 + 0.2 * down
    solid = under[..., 3] > 0
    under[solid, :3] = (under[..., :3] * keep + SHADE * (1 - keep))[solid]

    return under


def piece(index, strip, breaks):
    columns = np.arange(WIDE)[None]
    inside = (columns >= breaks[:, index:index + 1]) & (columns < breaks[:, index + 1:index + 2])
    top = strip.copy()
    top[~inside] = 0

    # bedding between the paving and its vault
    bed = np.zeros((HIGH, WIDE), bool)
    low = slice(OVER + 6, OVER + 11)
    bed[low] = inside[low] & np.roll(inside[low], 2, axis=1) & np.roll(inside[low], -2, axis=1)

    out = blank(WIDE, HIGH)
    out[bed] = (*MORTAR, 255)
    for layer in (vaulted(index, CUTS[index][0]), broken_edges(top)):
        solid = layer[..., 3] > 0
        out[solid] = layer[solid]

    return Image.fromarray(out, 'RGBA')


def bond(top, rows):
    """the zone's wall behind the cellar, course for course as the zone lays it, from its row `top` down"""
    fill = np.tile(kit('fill')[..., :3], (2, 2, 1)).astype(float)
    row = (top + FILL_ROW) % 208

    return fill[row:row + rows, (LEFT + FILL_X) % 480:][:, :WIDE]


def wall(top, rows):
    down = np.arange(rows) + top - (FLOOR - OVER)
    at = [row for row, *_ in WALL]
    keep = np.interp(down, at, [kept for _, kept, _ in WALL])[:, None, None]
    laid = np.stack([np.interp(down, at, [tone[i] for *_, tone in WALL]) for i in range(3)], axis=1)[:, None]
    out = np.full((rows, WIDE, 4), 255, np.uint8)
    out[..., :3] = np.rint(bond(top, rows) * keep + laid)

    return lit(lit(out, LEFT, top, NICHE, STRONG), LEFT, top, DAY, BRIGHT, SIFT)


def hole(strip, breaks):
    out = blank(WIDE, HIGH)
    out[:BEHIND] = wall(FLOOR - OVER, BEHIND)
    columns = np.arange(WIDE)[None]
    for side, stays in ((0, columns < breaks[:, :1]), (1, columns >= breaks[:, -1:])):
        end = strip.copy()
        end[~stays] = 0
        solid = broken_edges(end)[..., 3] > 0
        out[solid] = end[solid]
        rng = dice(f'fall-hole-{side}')
        for down, long in (((10, 9), (15, 4)) if side == 0 else ((10, 5), (15, 8))):
            brick(out, (0 if side == 0 else WIDE - long - 1, OVER + down, long, 4), rng, CLAY, chipped=1)

    # nothing hangs over the walk line but the blades of the ends that stay
    out[:OVER - 3] = 0

    return Image.fromarray(out, 'RGBA')


def puffs():
    """five steps of one puff, its light side to the upper left, breaking up from its foot"""
    tones = [(218, 192, 146), (184, 152, 110), (134, 112, 90)]
    out = {}
    for step, (across, down, rise) in enumerate(((1.6, 1.2, 10), (2.6, 1.8, 9), (3.6, 2.2, 7), (4.4, 2.2, 5), (4.8, 2, 3))):
        rng = dice(f'fi-puff-{step}')
        values = blank(14, 13)
        for lump in range(4):
            x, y = 7 + (lump - 1.5) * across * 0.5, rise + rng.uniform(-1, 1)
            wide = down * rng.uniform(0.7, 1)
            for py in range(13):
                for px in range(14):
                    far = np.hypot((px - x) / 1.2, py - y) / wide
                    if far < 1 and rng.random() > (step - 1) * 0.17:
                        turned = (px - x) * 0.5 + (py - y) * 0.85
                        dot(values, px, py, tones[0 if turned < -0.5 else 1 if turned < wide * 0.4 else 2])

        out[f'fall-puff-{step}'] = Image.fromarray(values, 'RGBA')

    return out


def main():
    strip, breaks = paving(), cuts()
    made = {'fall-hole': hole(strip, breaks)}
    boxes = []
    for i in range(PIECES):
        whole = piece(i, strip, breaks)
        box = whole.getbbox()
        made[f'fall-floor-{i}'] = whole.crop(box)
        boxes.append((f'fall-floor-{i}', 'x', box[0] - WIDE // 2, 'rise', OVER - box[1], 'wide', box[2] - box[0]))

    print(*boxes, sep='\n')
    looked({**made, **puffs()}, 6)
    if only_looking():
        return

    tones = {name: art.palette_of([image for key, image in made.items() if key.startswith(name)], 40) for name in ('fall-hole', 'fall-floor')}
    for name, image in made.items():
        art.save(art.onto(image, tones['fall-hole' if name == 'fall-hole' else 'fall-floor']), f'{BACK}/{name}.png')

    for name, image in puffs().items():
        art.save(image, f'{BACK}/{name}.png')


if __name__ == '__main__':
    main()
