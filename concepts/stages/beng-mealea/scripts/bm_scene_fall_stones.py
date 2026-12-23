"""The stones he falls between, one by one, and the ends of the two floors that broke: the sun is on what
faces it at the top of the way and none of it further down."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_fall_light import FLOOR, GALLERY, HALL, NEXT, box

EVENING = ramp('#1b2f43', '#3f4a50', '#64645a', '#8d8164', '#b39f70', '#d3bd84', '#ead9a4', '#f8efc9')
SHADY = ramp('#12263b', '#1b3851', '#254b67', '#33607d', '#477892', '#6594a8', '#91b5bf', '#c3d6d2')
# the wall over the next gallery, in that gallery's own slate
SLATE = ramp('#101c30', '#1a2b44', '#233b58', '#2d4b6b', '#3a5c7e', '#507595', '#7498af', '#a5c0cb')
DEEP = ramp('#0f2033', '#162e45', '#1f3f59', '#2b526e', '#3b6883', '#538299', '#7ba3b2', '#abc8ca')

# each broken floor, from the row it starts on to the one it ends on, how far its ends stand from his
# column, and how it widens to its foot
GALLERY_ENDS = (GALLERY, HALL + 8, -46, 50, 8)
HALL_ENDS = (FLOOR, NEXT + 10, -48, 55, 3)


def outline(there):
    """The pixels of a shape that touch what is not in it."""
    inner = np.pad(there, 1)

    return there & ~(inner[:-2, 1:-1] & inner[2:, 1:-1] & inner[1:-1, :-2] & inner[1:-1, 2:])


def shape(size, seed, torn):
    """A stone's outline: a corner or two knocked off, and the end it broke at (`torn`, -1 for its left)."""
    tall, wide = size
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:tall, 0:wide]
    there = np.ones(size, bool)
    for left, top in ((0, 0), (1, 0), (0, 1), (1, 1)):
        off = int(random.choice([0, 0, 1, 1, 3, 5] if min(size) > 9 and wide > 22 else [0, 1, 1, 2]))
        there &= np.abs(x - left * (wide - 1)) + np.abs(y - top * (tall - 1)) >= off

    if torn:
        teeth = np.interp(np.arange(tall), np.linspace(0, tall, 5), random.uniform(0, 6, 5)).round()
        there &= (x if torn < 0 else wide - 1 - x) >= teeth[:, None]

    return there


def cracked(tall, wide, seed):
    """A crack from the stone's top edge out through its right one: a mark that ended inside it would read as a sign."""
    columns = np.arange(wide)
    start = int(wide * 0.3)
    foot = tall * 0.8 * np.clip((columns - start) / (wide - start), 0, 1) ** 1.4 + noise((max(wide, 16), 1), (3, 1), seed + 2)[0, :wide] * 1.6
    foot = np.clip(foot.round(), 0, tall - 1)
    before = np.concatenate([[0], foot[:-1]])
    y = np.arange(tall)[:, None]

    return (columns >= start) & (y >= np.minimum(foot, before)) & (y <= np.maximum(foot, before))


def block(rgb, spot, tones, base, seed, torn=0):
    """One stone with its joint round it: worn at its corners, lit along its upper left, its face stained
    and now and then cracked through."""
    left, top, right, bottom = spot
    area = rgb[box(left, top, right, bottom)]
    tall, wide = area.shape[:2]
    if tall < 4 or wide < 4:
        return None

    there = shape((tall, wide), seed, torn)
    y, x = np.mgrid[0:tall, 0:wide]
    face = noise((wide, tall), (8, 4), seed)
    tone = base + np.where(face > 0.28, 0.9, np.where(face < -0.36, -0.9, 0)) - (y > tall * 0.72) * 0.7
    if seed % 5 == 0 and wide > 14:
        split = cracked(tall, wide, seed)
        tone[np.roll(split, 1, 0) & (y > 0)] += 0.9
        tone[split] = base - 2.6

    inner = there & ~outline(there)
    rim = outline(inner)
    lit = rim & ((x < 3) | (y < 2) | ~np.roll(inner, 1, 1)) & (y < tall - 3)
    tone[lit] += 1.3 - 0.8 * (noise((wide, tall), (5, 5), seed + 1) > 0.35)[lit]
    tone[rim & ~lit] -= 0.8
    tone[there & ~inner] = 0
    area[there] = tones[np.clip(tone.round(), 0, 7).astype(int)][there]

    return there


def courses(ends, seed):
    """The rows of stones of a broken floor: [top, bottom, left end, right end] of each."""
    first, last, left, right, wider = ends
    random = np.random.default_rng(seed)
    row, found = first, []
    while row < last - 4:
        tall = min(int(random.integers(10, 19)), last - row)
        tall = last - row if last - row - tall < 6 else tall
        share = (row - first) / max(1, last - first)
        slip = lambda: int(random.integers(-5, 6))
        found.append((row, row + tall, left - round(wider * share) + slip(), right + round(wider * share) + slip()))
        row += tall

    return found


def broken_ends(rgb, own, ends, seed, tones):
    """The stones on both sides of the way he falls. The right side looks at the sun: `tones` are its
    ramps from the first course down; the left one is in its own shade but for its upper edge."""
    random = np.random.default_rng(seed + 5)
    for number, (top, bottom, left, right) in enumerate(courses(ends, seed)):
        lit = tones[min(number, len(tones) - 1)]
        dark = SHADY if lit is EVENING else lit
        for deep in (1, 0):
            wide = int(random.integers(17, 31))
            near, far = wide * deep, wide * (deep + 1) + 2
            for spot, colours, base, torn in (
                ((left - far, top, left - near + 1, bottom), dark, 3.0, 1),
                ((right + near - 1, top, right + far, bottom), lit if deep == 0 else SHADY if lit is EVENING else lit, 3.9 - deep * 0.8, -1),
            ):
                there = block(rgb, spot, colours, base, int(random.integers(1 << 20)), 0 if deep else torn)
                if there is not None:
                    own[box(*spot)] |= there
