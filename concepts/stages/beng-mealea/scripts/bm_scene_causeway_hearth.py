"""The raiders' breakfast (`dress/moat-hearth-0..7`): a pot on canes over three crossed logs in a ring of stones, two
fallen blocks behind them against the wind. One tall tongue licks at the pot and two low ones split off beside
it; the coals glow between the logs, sparks go up past the pot, and the blocks are warm where they look at them."""
import numpy as np
from PIL import Image

from bm_inks import FLAME
from bm_kit_matter import ramp
from bm_props_bits import beam
from bm_props_matter import blank, drawn, grounded, lay, painted, put
from bm_props_shapes import stone
from bm_save import BACKDROPS, home_of

FRAMES = 8
WIDE, TALL, POT = 44, 43, 23
MIDDLE, BED = 21, 37
FIRE = np.asarray(FLAME)
WARM = ramp('#7d3b1c', '#c5672a', '#f0a13c')
# the blocks behind the fire (left, top, wide, tall, how light, its ink), and how far the light goes on them: its reach
# and how light it is there
BLOCKS, GLOW = ((7, 29, 16, 12, 0.52, 'stone'), (22, 27, 14, 14, 0.4, 'odd_stone')), ((0.42, 0.62), (0.7, 0.44), (0.92, 0.3))
# half as wide as a tongue is at its widest, from its root to its tip
LICK = ((0, 0.1, 0.28, 0.55, 0.8, 1), (0.66, 0.92, 1, 0.62, 0.3, 0.08))
# (how much of the tongue, its colour) from its skin to its heart
SKINS = ((1, 2), (0.8, 3), (0.6, 4), (0.4, 5), (0.24, 6))
# (its middle, how wide, how tall, its beat, how far it leans)
TALL_ONE, LOW = (21, 4.6, 14, 0.0, 1.0), ((14, 2.7, 6.5, 2.2, -1.2), (28, 3.0, 7.5, 4.4, 1.6))
# the frames in which a lick of the tall one has come off it, and how far over its tip that is
LOOSE = {2: 0, 3: 2, 6: 0, 7: 2}
# a spark each: where it leaves the fire, and how far it drifts as it climbs
SPARKS = ((11, -3, 0), (31, 4, 3), (15, -5, 5))
LOG_END = ('.kkk.', 'khook', 'kohmk', 'komdk', '.kkk.')
LOG_INKS = dict(k=('earth', 0.05), h=('straw', 0.9), o=('straw', 0.68), m=('straw', 0.5), d=('earth', 0.5))


def standing():
    """The blocks, the canes down to the paving, the ring of stones and the logs on their ash."""
    out = blank(WIDE, TALL)
    for left, top, wide, tall, base, ink in BLOCKS:
        put(out, stone(wide, tall, 14 + left, base=base, wear=2), ink, left, top)

    looks_at_it(out)
    put(out, np.full((4, 26), 0.12), 'earth', 9, TALL - 4)
    for start, end in (((14, 16), (4, 41)), ((29, 16), (39, 41))):
        beam(out, start, end, 3.6, 'bamboo', 5, base=0.56)

    for start, end, base in (((11, 40), (29, 35), 0.4), ((32, 40), (14, 35), 0.52)):
        beam(out, start, end, 4, 'earth', 7, base=base)

    for x in (9, 30):
        lay(out, drawn(LOG_END, LOG_INKS), x, 37)

    for x, wide, high, base in ((4, 8, 5, 0.62), (33, 8, 5, 0.42), (14, 6, 3, 0.56), (23, 7, 3, 0.46)):
        put(out, stone(wide, high, x, base=base, wear=0), 'stone', x, TALL - high)

    return np.asarray(painted(out, 'moat')).copy()


def looks_at_it(out):
    """The fire on the blocks' faces: warm by the flames, a step down twice, their own blue at both ends."""
    y, x = np.mgrid[0:TALL, 0:WIDE]
    far = np.hypot((x - MIDDLE) / 13, (y - BED + 2) / 13) + ((x * 3 + y * 5) % 7 < 2) * 0.05
    for reach, light in reversed(GLOW):
        on = (far < reach) & np.isin(out.ink, ('stone', 'odd_stone', 'lamplit')) & (out.light > 0.12)
        out.ink[on], out.light[on] = 'lamplit', light + (y[on] % 7 == 1) * 0.06


def tongue(pixels, shape, frame, free):
    """One tongue, skin by skin; its tip goes over and comes back, a beat late to its root. `free` is where it may be."""
    middle, wide, tall, beat, lean = shape
    turn = 2 * np.pi * frame / FRAMES + beat
    high = tall * (0.86 + 0.16 * np.sin(turn) + 0.07 * np.sin(2 * turn + 1))
    for part, colour in SKINS:
        own = high * part
        for step in range(max(2, round(own))):
            share = step / max(1, own - 1)
            up = step / tall
            half = wide * part ** 0.8 * np.interp(share, *LICK)
            at = middle + lean * up ** 1.6 + np.sin(turn - up * 3.2) * 1.7 * up
            for x in range(round(at - half), round(at + half) + 1):
                if free[BED - step, x]:
                    pixels[BED - step, x] = (*FIRE[colour], 255)

    return round(BED - high), round(middle + lean + np.sin(turn - 3.2) * 1.7)


def coals(pixels, frame):
    """What has burnt through between the logs, one coal after another brightening."""
    for i, (x, y) in enumerate(((15, 38), (17, 39), (18, 38), (20, 39), (21, 38), (23, 39), (24, 38), (26, 39), (27, 38), (21, 40), (19, 40))):
        glow = np.sin(i * 2.3 + frame * 2 * np.pi / FRAMES)
        pixels[y, x] = (*FIRE[4 if glow > 0.5 else 3 if glow > -0.3 else 2], 255)


def sparks(pixels, frame):
    """Each climbs past the pot in eight beats, bright at first and red at its end."""
    for x, drift, late in SPARKS:
        age = (frame + late) % FRAMES
        y, at = BED - 8 - age * 4, x + round(drift * age / FRAMES + np.sin(age * 1.3))
        if 0 <= y and 0 <= at < WIDE and pixels[y, at, 3] == 0:
            pixels[y, at] = (*FIRE[5 if age < 3 else 4 if age < 5 else 3], 255)


def warmed(pixels):
    """Its light on the pot's belly and on the inner side of the canes."""
    solid = pixels[..., 3] > 0
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    bamboo = (green > blue + 40) & (red < green + 34) & (red + green + blue > 230)
    for x in range(MIDDLE - 9, MIDDLE + 10):
        foot = np.flatnonzero(solid[:POT + 1, x])[-1]
        near = abs(x - MIDDLE - 1) < 6
        pixels[foot, x, :3] = WARM[1 if near else 0]
        pixels[foot - 1, x, :3] = WARM[0] if near else pixels[foot - 1, x, :3]

    for y in range(POT + 3, 40):
        for side in (np.arange(MIDDLE - 1, 2, -1), np.arange(MIDDLE + 2, WIDE - 2)):
            cane = side[bamboo[y, side]]
            if cane.size:
                pixels[y, cane[0], :3] = WARM[2]


def hearth(frame):
    pixels = standing()
    pot = np.asarray(Image.open(home_of(BACKDROPS / 'dress/moat-pot-hot-0.png')).convert('RGBA'))[:POT]
    left = (WIDE - pot.shape[1]) // 2
    seen = pot[..., 3] > 0
    pixels[:POT, left:left + pot.shape[1]][seen] = pot[seen]
    # the flames go up behind the pot
    free = np.ones((TALL, WIDE), bool)
    free[:POT] = pixels[:POT, :, 3] == 0
    warmed(pixels)
    for low in LOW:
        tongue(pixels, low, frame, free)

    tip, at = tongue(pixels, TALL_ONE, frame, free)
    if frame in LOOSE:
        pixels[tip + 1, at] = pixels[tip + 2, at]
        for y in range(tip - 2 - LOOSE[frame], tip - LOOSE[frame]):
            if free[y, at]:
                pixels[y, at] = (*FIRE[3], 255)

    coals(pixels, frame)
    sparks(pixels, frame)

    return grounded(Image.fromarray(pixels), 'moat')
