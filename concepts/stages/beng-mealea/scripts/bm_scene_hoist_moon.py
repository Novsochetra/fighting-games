"""The last light of the shaft, a little under its rim: a cleft between two slabs of the heap that goes up to the open
air, the first of the evening's silver that falls through it, and the ledge it lands on, where the rain has made a
basin and white flowers have opened for the night. Every spot is the shaft's own, as in bm_scene_hoist_parts.py."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_props_lines import grow
from bm_props_matter import blank, lay
from bm_scene_hoist_light import grid
from bm_scene_hoist_parts import TALL, WIDE
from bm_scene_hoist_slabs import fallen
from bm_scene_pass_cellar import stone
from bm_scene_pass_ledges import moss

# the cleft row by row: (row, its left edge, its right one), its rim hidden by the court's own stones
CLEFT = ((50, 464, 490), (72, 465, 496), (86, 467, 499), (98, 474, 500), (108, 481, 499), (118, 489, 498))
# the ends of the stones round it: (the row each goes on to, how far it juts in from the left, from the right)
JUTS = ((70, 1, 0), (76, 5, 0), (82, 5, 6), (88, 0, 6), (92, 0, 1), (97, 7, 1), (100, 7, 3), (103, 5, 4), (107, 1, 2), (112, 3, 0), (119, 0, 2))
# the twig of the court that hangs into it, its leaves as (how far down it, which way), and the one star out yet
TWIG = ((501, 78), (495, 83), (488, 87), (481, 88))
LEAVES, STAR = ((0.3, -1), (0.42, 1), (0.6, -1), (0.74, 1), (0.9, 1), (1, -1)), (492, 93)
LEAF = ('kk...', '.kkk.', '..kkk', '...m.')
# the ledge: its row, its stones as (from, to, how deep), and the basin worn into it
LEDGE, STONES, BASIN = 152, ((492, 519, 13), (519, 556, 15), (556, 583, 11)), (524, 553)
SKY = ramp('#225a72', '#2f7287', '#478f98', '#6bada6')
EDGE = (150, 208, 196)
# what each step of it adds to a stone: red comes last, or dark teal would go grey and not light
ADDS = np.array([(0, 0, 0), (8, 22, 24), (22, 44, 44), (50, 74, 70), (92, 112, 100)], float)
WATER = ramp('#123b46', '#1f5c63', '#4f9a96', '#a9dcc8', '#effff0')
PETAL, HEART = (232, 246, 232), (214, 222, 150)
SHADED, STARLIGHT = (15, 40, 50), ((122, 176, 172), (240, 252, 240))
LEAF_INK = dict(k=(15, 44, 52), m=(38, 84, 82))
STEM = ((22, 74, 66), (46, 110, 88), (88, 152, 112))
# (its root on the ledge, how tall, which way it leans, how many leaves)
PLANTS = ((500, 13, -3, 3), (506, 9, 2, 2), (512, 6, -1, 2), (563, 11, 3, 3), (570, 15, -2, 4), (577, 8, 2, 2))
BLOOMS = ((497, 137), (508, 142), (503, 146), (566, 140), (568, 135), (574, 145), (579, 143), (561, 147))


def cleft():
    """Which pixels are open, and how near its right side each of them is."""
    rows, left, right = np.array(CLEFT, float).T
    y, x = np.arange(TALL), np.arange(WIDE)[None]
    ragged = 0.9 * noise((TALL, 16), (4, 16), 91)[0]
    ends, near, far = np.array(JUTS).T
    which = np.searchsorted(ends, y, side='right').clip(0, len(ends) - 1)
    first, last = np.interp(y, rows, left) + ragged + near[which], np.interp(y, rows, right) + ragged - far[which]
    inside = (y >= rows[0]) & (y <= rows[-1])

    return (x >= first[:, None]) & (x < last[:, None]) & inside[:, None]


def slabs(out):
    """The two that lean on one another round the cleft, the shelf under it, and the basin's lip."""
    for box, light, seed in (((452, 56, 474, 104), 0.5, 5), ((497, 58, 527, 108), 0.44, 8), ((474, 104, 500, 124), 0.46, 7), ((520, 104, 548, 120), 0.4, 6)):
        lay(out, fallen(box, light, seed), box[0] - 4, box[1] - 4)

    ragged = 1.8 * noise((WIDE, 16), (7, 16), 33)[0]
    for first, last, deep in STONES:
        stone(out, (first, LEDGE, last, LEDGE + deep), 0.52, first)
        for column in range(first, last):
            foot = LEDGE + deep - 2 + round(ragged[column])
            out.light[foot:foot + 2, column] = 0.05

        out.light[LEDGE, first:last - 1], out.light[LEDGE + 1, first:last - 2] = 0.98, 0.84

    # under it the shade it throws on the heap
    x, y = np.arange(WIDE)[None], np.arange(TALL)[:, None]
    under = (x >= 494) & (x < 584) & (y >= LEDGE + 13) & (y < LEDGE + 24) & ~np.isnan(out.light)
    out.light[under] = (out.light * np.clip(0.3 + (y - LEDGE - 13) / 14, 0, 1))[under]

    part = blank(100, 24)
    lay(part, type(out)(out.light[LEDGE - 2:LEDGE + 22, 488:588].copy(), out.ink[LEDGE - 2:LEDGE + 22, 488:588].copy()))
    lay(out, moss(part, 5, much=0.5), 488, LEDGE - 2)

    # roots that came down with the light, one of them right over the greater block
    for points, thick, seed in ((((512, 60), (505, 78), (513, 96), (508, 114), (516, 134)), (2.6, 1), 8), (((486, 60), (484, 84), (490, 108), (486, 132), (494, 150)), (3, 1), 3), (((530, 62), (538, 88), (533, 112), (541, 134)), (3.4, 1), 5)):
        left, top = min(x for x, _ in points) - 12, 56
        piece = type(out)(out.light[top:160, left:left + 40].copy(), out.ink[top:160, left:left + 40].copy())
        grow(piece, [(x - left, y - top) for x, y in points], thick, seed, base=0.5)
        lay(out, piece, left, top)

    return out


def silver():
    """How much of it falls on every spot: a slanted sheet from the cleft to the ledge, brightest where it lands."""
    y, x = np.mgrid[0:TALL, 0:WIDE].astype(float)
    down = np.clip((y - 84) / (LEDGE - 84), 0, 1.4)
    left, right = 486 + 26 * down, 495 + 66 * down
    inside = np.minimum(x - left, right - x) / 7
    body = np.clip(inside + 0.5, 0, 1) * (y > 84) * np.where(y < LEDGE + 2, 1, np.clip(1 - (y - LEDGE - 2) / 12, 0, 1))
    # it comes down in three bars with a little less between them
    share = (x - left) / np.maximum(right - left, 1)
    bars = 0.74 + 0.26 * (np.abs((share * 3) % 1 - 0.5) < 0.34)
    round_it = np.clip(1.1 - np.hypot((x - 536) / 74, (y - LEDGE + 8) / 46), 0, 1)

    return np.clip(body * bars * (0.72 + 0.38 * down) + 0.5 * round_it, 0, 1.2)


def moonlit(pixels, light):
    """The cleft opened on the evening, its silver on the stones, and what lives where it lands."""
    y, x = np.mgrid[0:TALL, 0:WIDE].astype(float)
    opened = cleft()
    sky = np.clip((y - 74) / 12 + 0.4 * noise((WIDE, TALL), (9, 9), 6), 0, 3.99)
    pixels[opened, :3] = SKY[np.floor(sky + grid(TALL, WIDE) * 0.9 - 0.45).clip(0, 3).astype(int)][opened]
    evening(pixels, opened)
    pixels = rimmed(pixels, opened)

    much = silver()
    level = np.floor(much * 3.4 + grid(TALL, WIDE) * 0.5 - 0.1).clip(0, 4).astype(int)
    lit = (level > 0) & ~opened & (pixels[..., 3] > 0)
    toned = pixels[..., :3] * (1 + 0.05 * level)[..., None] + ADDS[level] * (0.35 + 0.9 * np.clip(light, 0, 1))[..., None]
    pixels[lit, :3] = toned.round().clip(0, (232, 250, 236))[lit]

    basin(pixels)
    for plant in PLANTS:
        grown(pixels, *plant)

    for spot in BLOOMS:
        bloom(pixels, *spot)

    return pixels


def rimmed(pixels, opened):
    """The stones round it: the ends turned to the sky take a little of it, less the deeper in, and what hangs over it
    is dark against it."""
    for away, more in ((3, 0.12), (2, 0.3), (1, 0.52)):
        turned = ~opened & (np.roll(opened, away, 1) | np.roll(opened, away, 0))
        worn = grid(TALL, WIDE) < 0.35 + 0.65 * (away < 3)
        pixels[turned & worn, :3] = (pixels[..., :3] * (1 - more) + np.array(EDGE) * more)[turned & worn].round()

    pixels[~opened & (np.roll(opened, -1, 0) | np.roll(opened, -1, 1)), :3] = SHADED

    return pixels


def evening(pixels, opened):
    """What there is to see in it: leaves of the court against the sky, and a star."""
    x, y = STAR
    pixels[y, x - 1:x + 2, :3] = pixels[y - 1:y + 2, x, :3] = STARLIGHT[0]
    pixels[y, x, :3] = STARLIGHT[1]
    for (x, y), (to_x, to_y) in zip(TWIG, TWIG[1:]):
        for step in np.linspace(0, 1, 9):
            pixels[round(y + (to_y - y) * step), round(x + (to_x - x) * step), :3] = LEAF_INK['k']

    along = np.linspace(0, 1, len(TWIG))
    for share, way in LEAVES:
        left, top = (round(np.interp(share, along, spots)) for spots in zip(*TWIG))
        for row, line in enumerate(LEAF):
            for column, letter in enumerate(line):
                spot = top + row, left + (column if way > 0 else -column)
                if letter != '.' and opened[spot]:
                    pixels[*spot, :3] = LEAF_INK[letter]


def basin(pixels):
    """Still water a hand deep: a dark line under its far edge, the cleft lying in it, a lip where it runs over."""
    first, last = BASIN
    for row, tones in enumerate(((1, 1, 2, 2, 1), (2, 3, 4, 3, 2), (1, 2, 3, 2, 1))):
        for x in range(first + row, last - row):
            part = (x - first) / (last - first)
            pixels[LEDGE + row, x, :3] = WATER[tones[min(4, int(part * 5))]]

    pixels[LEDGE + 3, first + 3:last - 3, :3] = WATER[0]
    for row in range(LEDGE + 2, LEDGE + 16):
        pixels[row, last - 4 + (row % 5 == 0), :3] = WATER[3 if row % 3 else 4]


def grown(pixels, root, tall, lean, leaves):
    """A tuft of narrow leaves, each lit along its upper side."""
    for leaf in range(leaves):
        side = (leaf - (leaves - 1) / 2) * 3.2 + lean
        high = tall - abs(leaf - leaves // 2) * 2
        for step in range(high):
            part = step / max(1, high - 1)
            x, y = round(root + side * part ** 1.6), LEDGE - 1 - step + round(max(0, part - 0.7) * abs(side) * 0.8)
            pixels[y, x, :3] = STEM[2 if part > 0.55 else 1]
            if step % 3 == 1 and x + 1 < WIDE:
                pixels[y, x + 1, :3] = STEM[0]


def bloom(pixels, x, y):
    for across, down in ((0, -1), (-1, 0), (1, 0), (0, 1)):
        pixels[y + down, x + across, :3] = PETAL

    pixels[y, x, :3] = HEART
    pixels[y + 2, x, :3] = STEM[1]
