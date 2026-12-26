"""The healing water of the Island once it is free, into `dress/is-spring-*`: a thread out of the outermost mouth of each
naga, bent away from it as it falls to the lake (`left`, `right`), and the spring of the sanctuary, that runs from the sill
of its door over the terraces and down the stair (`stair`). The water is the painter's (`w-falls-b`, np_water_falls.py), its
rows moved on two at a time, clear where the painter has it dark, so the stone is seen through it. `foam` is where each
strikes the lake, `rings` what goes out over it. They lie on `island-temple`; this prints the offsets neak-pean-air-island-spring.js holds.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_spring.py
"""
import numpy as np
from PIL import Image

from np_water_falls import INKS, ROUND, body
from np_water_join import turned
from np_water_pieces import crowns, low_foam
from np_water_ring import light_of
from np_zone_island_kit import TALL, picture_of
from np_zone_island_life import PAD, overlay

WIDE = 416
# pictures of what runs, each so many rows further on, and of what breaks or spreads
FRAMES, BEATS = 16, 8
RUN = ROUND // FRAMES
# the lake's line under the sanctuary
LAKE = 130
# the painter's six inks from the crests down, as the noon has them on this lake; the two darkest are the gaps
TONES = ((240, 244, 218), (204, 228, 206), (150, 198, 186), (92, 154, 150))
# the bundle that stays one rope all the way down; the threads beside it are torn
ROPE = 'thin-a'
# where each mouth is, how far from it the thread has gone when it meets the lake, and what it is of: bundle, columns
# beside its middle, rows ahead of the others, the row it begins to be seen at
MOUTHS = {
    'left': ((143, 82), -7, (('single-b', 0, 30, 14), ('single-a', -4, 12, 24), ('thin-a', -3, 0, 0))),
    'right': ((315, 82), 2, (('single-a', -3, 44, 16), ('single-b', 2, 8, 26), ('thin-a', -2, 24, 0))),
}


def light(name):
    """A bundle in the tones of the noon, clear between its threads."""
    pixels = np.asarray(body(name)).copy()
    ink = np.abs(light_of(pixels[..., :3].astype(float))[..., None] - np.array(INKS)).argmin(-1)
    solid = (pixels[..., 3] > 0) & (ink < len(TONES))
    pixels[~solid] = 0
    pixels[solid, :3] = np.array(TONES)[ink[solid]]

    return pixels


def screen():
    return np.zeros((TALL, WIDE, 4), np.uint8)


def laid(out, row, left, strip):
    solid = strip[:, 3] > 0
    out[row, left:left + len(strip)][solid] = strip[solid]


def whole(strip):
    """One body of water from its lit side to its shaded one."""
    solid = np.flatnonzero(strip[:, 3])
    if not len(solid):
        return strip

    out = strip.copy()
    inside = out[solid[0]:solid[-1] + 1]
    inside[inside[:, 3] == 0] = (*TONES[2], 255)
    inside[-1] = (*TONES[3], 255)

    return out


def thread(name, beat):
    """What comes out of one mouth: level at first, and ever steeper."""
    (x, top), away, parts = MOUTHS[name]
    out = screen()
    for bundle, beside, ahead, begins in parts:
        rows = light(bundle)
        for down in range(begins, LAKE - top):
            strip = rows[(down - beat * RUN - ahead) % ROUND]
            bent = away * np.sqrt(down / (LAKE - top))
            left = int(round(PAD + x + bent + beside * min(1, 0.4 + down / 30)))
            laid(out, top + down, left, whole(strip) if bundle == ROPE else strip)

    return picture_of(out.astype(float))


# the spring's way down from the sill, counted from the door's middle: the rows of each course it falls over, and the
# tongues it falls in, `(first column, how wide)`, ever more of them; between two courses it lies on a step
SPRING = 235
COURSES = (
    (78, 85, ((-3, 5),)),
    (85, 101, ((-5, 4), (0, 5))),
    (101, 107, ((-8, 5), (-1, 6))),
    (107, 113, ((-11, 3), (-7, 5), (1, 5), (7, 2))),
    (113, 119, ((-12, 6), (-4, 4), (2, 6), (10, 3))),
    (119, 126, ((-15, 3), (-11, 6), (-3, 6), (5, 5), (11, 4))),
    (126, 131, ((-18, 5), (-12, 7), (-3, 7), (5, 6), (13, 5))),
)


def stair(beat):
    out = screen()
    rows = np.concatenate([light(name) for name in ('middle-b', 'broad-b', 'thin-b')], 1)
    for turn, (top, foot, tongues) in enumerate(COURSES):
        for left, wide in tongues:
            shift = (left * 5 + turn * 11) % (rows.shape[1] - wide)
            for row in range(top, foot):
                moved = (row - beat * RUN + turn * 19 + left) % ROUND
                strip = rows[moved, shift:shift + wide].copy()
                strip[strip[:, 3] == 0] = (*TONES[2], 205)
                strip[(strip[:, :3] == TONES[0]).all(-1), :3] = TONES[1]
                strip[ragged(moved, wide)] = 0
                laid(out, row, PAD + SPRING + left, strip)

        on_step(out, top, tongues, beat // 4 + turn)

    return picture_of(out.astype(float))


def ragged(row, wide):
    """The columns at a tongue's sides that it leaves dry on this row, as its edge is never a ruler's."""
    dry = np.zeros(wide, bool)
    dry[0], dry[-1] = row // 3 % 3 == 0, row // 4 % 3 == 1

    return dry


def on_step(out, row, tongues, beat):
    """Where it comes over an edge it lies on the whole step, thin between the tongues, light where it bends into them."""
    (first, _), (last, wide) = tongues[0], tongues[-1]
    for column in range(first - 1, last + wide + 1):
        if (column * 7 + beat * 3) % 11 > 0:
            out[row, PAD + SPRING + column] = (*TONES[2], 220)

    for i, (left, wide) in enumerate(tongues):
        start = PAD + SPRING + left
        out[row, start:start + wide] = (*TONES[1], 255)
        out[row, start + (beat + i) % 2:start + wide - 1 - (beat + i) % 3] = (*TONES[0], 255)


def toned(piece):
    """A painted piece of foam in the tones of the noon."""
    pixels = np.asarray(piece).copy()
    ink = np.abs(light_of(pixels[..., :3].astype(float))[..., None] - np.array(INKS)).argmin(-1)
    solid = pixels[..., 3] > 0
    pixels[solid, :3] = np.array(TONES)[np.minimum(ink, len(TONES) - 1)][solid]

    return Image.fromarray(pixels)


# a drop's crown as it comes up and sinks again
CROWN = (0, 1, 3, 1)


def foam(beat):
    """Where each strikes the lake: a crown under a thread, low foam along the last step."""
    out = Image.new('RGBA', (WIDE, TALL))
    for turn, ((x, _), away, _) in enumerate(MOUTHS.values()):
        crown = toned(crowns()[CROWN[(beat // 2 + turn) % 4]])
        crown = turned(crown) if turn else crown
        out.alpha_composite(crown, (PAD + x + away - crown.width // 2, LAKE + 2 - crown.height))

    low = toned(low_foam()[0]).crop((0, 5, 77, 11))
    for side, look in ((-20, low), (4, turned(low))):
        shift = (0, 3, 1, 5)[beat // 2 % 4]
        out.alpha_composite(look.crop((4 + shift, 0, 26 + shift, 6)), (PAD + SPRING + side, LAKE - 3))

    return out


# the rings that go out over the lake from the stair: how far the first is as it begins, how far they run, their
# flatness, and the arcs that are seen of each, in turns of a circle
RINGS = {'near': 20, 'far': 66, 'flat': 0.26, 'count': 2}
ARCS = ((0.02, 0.09), (0.13, 0.2), (0.24, 0.29), (0.33, 0.42), (0.46, 0.49))


def rings(beat):
    out = screen()
    for number in range(RINGS['count']):
        share = (beat / BEATS + number) / RINGS['count']
        wide = RINGS['near'] + (RINGS['far'] - RINGS['near']) * share
        chance = np.random.default_rng(40 + number)
        for first, last in ARCS:
            slip = chance.uniform(-0.02, 0.02)
            for turn in np.arange(first + slip, last + slip, 0.4 / (2 * np.pi * wide)):
                x = int(round(PAD + SPRING + wide * np.cos(turn * 2 * np.pi)))
                row = int(round(LAKE + wide * RINGS['flat'] * np.sin(turn * 2 * np.pi)))
                if row > LAKE:
                    out[row, x] = (*TONES[1], int(170 * (1 - share) // 34 * 34))

    return picture_of(out.astype(float))


def build():
    for name in MOUTHS:
        overlay(f'is-spring-{name}', [thread(name, beat) for beat in range(FRAMES)])

    overlay('is-spring-stair', [stair(beat) for beat in range(FRAMES)])
    for name, part in (('foam', foam), ('rings', rings)):
        overlay(f'is-spring-{name}', [part(beat) for beat in range(BEATS)])


if __name__ == '__main__':
    build()
