"""The two sugar palms off the far landing, drawn leaf by leaf: each a stalk and a fan of stiff rays that bend
over at their tips, sky between one leaf and the next, last year's hanging brown along the stem. No two heads
alike: the near one full and round, the far one young, thrown over by the wind on a stem that leans."""
import numpy as np

from bm_scene_crossing_crowns import leaves, painted
from bm_scene_crossing_fans import fan, stroke
from bm_scene_crossing_parts import RAMPS, aired, clear, lay, picture

WIDE, TALL = 112, 166
HAZE = 0.12
# (its heart, the foot of its stem, how thick that is, how far it bows out on its way, how many nuts)
PALMS = (((88, 100), (62, 163), 3, 5, 3), ((38, 60), (47, 163), 5, -2, 7))
# the leaves of a head, back to front: (which way, in half turns from the right and up; how long its stalk is;
# how long its rays; how far they are open, in half turns; how far their tips bend down; its step of green)
LEAVES = (
    ((0.72, 9, 9, 0.5, 2, 2), (0.36, 11, 10, 0.5, 2, 1), (0.02, 10, 11, 0.56, 4, 2), (-0.24, 8, 9, 0.5, 3, 1),
     (0.56, 12, 10, 0.44, 1, 3), (0.18, 12, 11, 0.52, 3, 3), (0.86, 6, 9, 0.56, 4, 3), (1.1, 5, 8, 0.5, 4, 2)),
    ((0.5, 14, 11, 0.5, 1, 1), (0.02, 13, 12, 0.56, 4, 1), (1.02, 14, 12, 0.54, 4, 2), (0.33, 14, 12, 0.5, 2, 2),
     (-0.2, 11, 11, 0.52, 3, 1), (1.23, 12, 10, 0.5, 3, 1), (0.66, 15, 12, 0.52, 1, 3), (0.17, 15, 11, 0.48, 3, 2),
     (0.84, 15, 12, 0.5, 2, 3), (0.42, 6, 10, 0.6, 1, 2), (0.95, 5, 10, 0.56, 3, 3), (0.08, 5, 9, 0.56, 3, 1)),
)
# what is dead of it and hangs: (how far out, how far down it begins, how long, how far it swings out)
DEAD = (((-3, 3, 15, -3), (3, 4, 11, 3)), ((-5, 4, 19, -4), (4, 5, 22, 3), (0, 6, 14, 0), (7, 3, 13, 5)))


def dead(tones, heart, number):
    """Last year's, folded shut, brown, each split into two or three points."""
    for out, down, long, swing in DEAD[number]:
        start = (heart[0] + out, heart[1] + down)
        for ray in (-1, 0, 1):
            end = (start[0] + swing + ray * 2, start[1] + long * (1 - 0.18 * abs(ray)))
            stroke(tones, start, end, 0, (4, 3, 1)[ray + 1], 2)


def nuts(tones, heart, many):
    """A bunch of them under the hub, round and dark, a light on each."""
    for across, down in ((-3, 3), (2, 4), (-1, 7), (5, 2), (-6, 5), (4, 8), (-4, 9))[:many]:
        x, y = heart[0] + across, heart[1] + down
        for line, half in ((-1, 1), (0, 1), (1, 0)):
            tones[y + line, x - half:x + half + 1] = 0

        tones[y - 1, x - 1] = 3


def stem(pixels, palm):
    """A lit side, a face, a shade as deep as its leaves'; the rings old leaves left on it nick its edges."""
    (x, y), (foot, row_foot), broad, bow, _ = palm
    stone = RAMPS['stone']
    for row in range(y + 4, row_foot + 1):
        share = (row - y) / (row_foot - y)
        middle = x + (foot - x) * share ** 1.35 + bow * np.sin(share * np.pi)
        wide = broad + (0.3 < share < 0.5) + (share > 0.86) + (share > 0.95)
        left, ringed = round(middle - wide / 2), row * 7 % 23 < 2
        for step in range(wide):
            tone = 6 if step == 0 else 4 if step == 1 else 1 if step >= wide - 1 - (wide > 5) else 3
            pixels[row, left + step] = (*stone[max(1, tone - (2 if ringed and step else 0))], 255)


def bank(out):
    """What they stand in: a low back of bushes, grass over it, no straight edge anywhere."""
    for x, wide, tall, seed, ramp in ((22, 40, 20, 41, 'leaf'), (56, 44, 17, 44, 'moss'), (38, 34, 13, 47, 'leaf'), (76, 24, 10, 49, 'moss')):
        bush = leaves(wide, tall, seed, ramp, size=4.4)
        lay(out, bush, x, TALL - 1)

    pixels, random = np.asarray(out).copy(), np.random.default_rng(6)
    leaf = RAMPS['leaf']
    for x in range(20, 104):
        for up in range(int(random.integers(0, 7) * np.sin((x - 18) / 88 * np.pi) + 1)):
            pixels[TALL - 1 - up, x] = (*leaf[4 if x % 3 == 0 else 2 if up < 2 else 3], 255)

    return picture(pixels[..., :3].astype(float), pixels[..., 3] > 0)


def sugar_heads():
    """The heads alone: what the wind moves."""
    out = clear(WIDE, TALL)
    for number, (heart, _, _, _, many) in enumerate(PALMS):
        brown, green = np.full((TALL, WIDE), np.nan), np.full((TALL, WIDE), np.nan)
        dead(brown, heart, number)
        for spec in LEAVES[number]:
            fan(green, heart, spec)

        nuts(green, heart, many)
        out.alpha_composite(painted(brown, 'dead'))
        out.alpha_composite(painted(green, 'leaf'))

    return aired(out, HAZE)


def sugar_stems():
    pixels = np.asarray(clear(WIDE, TALL)).copy()
    for palm in PALMS:
        stem(pixels, palm)

    return aired(bank(picture(pixels[..., :3].astype(float), pixels[..., 3] > 0)), HAZE)
