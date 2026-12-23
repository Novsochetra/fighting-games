"""The buffalo that wallows between two stones of the old road, near enough to see her eye: the mission's own
beast (bm_life_buffalo.py) in a warm slate with the sun along her back, her head held up out of the water.
As the raft comes by she lets herself down a hand's breadth, blows, and comes up again: her back, her ears,
her eyes and her nose never go under. The egret on her back is a picture of its own, and is gone by then."""
import numpy as np
from PIL import Image

from bm_inks import IRON
from bm_life_buffalo import BODY, INKS, drawn, ringed, skull
from bm_life_grid import placed
from bm_scene_crossing_parts import WATERS, clear, parts_of, picture

# her hide from its line to its wet lights, and the sun on her back
HIDE = np.array(((27, 38, 44), (49, 56, 59), (74, 78, 75), (105, 104, 93), (196, 188, 156)), float)
SUNNY = {'h': (188, 160, 104), 'H': (240, 217, 150), 'j': (52, 84, 78)}
# her horns are horn, not bone
HORNS = {'A': (92, 90, 78), 'B': (142, 132, 102), 'C': (188, 174, 130), 'D': (226, 212, 166)}
EYE = {(14, 39): (27, 38, 44), (14, 40): (246, 232, 190), (14, 41): (27, 38, 44), (15, 39): (27, 38, 44), (15, 40): (27, 38, 44), (13, 39): (188, 160, 104), (13, 40): (188, 160, 104)}
# the picture's size, her left edge on it, the row of the water, and how far her head is lifted
WIDE, LEFT, WATER, LIFT = 88, 16, 42, 3
# the row of her own picture the water comes to
DRY = 21 + LIFT
# (breath, ear, how far she has let herself down, how far her rings have gone out, how far her breath, how low she holds
# her head) of each picture: six she lies about in, then down, blowing, and up again, then four in which she only dips
# her muzzle and the rings go out from it
MOODS = ((0, 0, 0, 0, 0), (1, 0, 0, 1, 0), (0, 1, 0, 0, 0), (0, 2, 0, 1, 0), (0, 0, 0, 1, 0), (1, 0, 0, 0, 0),
         (0, 0, 2, 1, 0), (0, 1, 4, 3, 1), (0, 0, 4, 5, 2), (0, 2, 4, 7, 3), (0, 0, 2, 9, 0), (1, 0, 1, 11, 0),
         (0, 1, 0, 0, 0, 1), (0, 2, 0, 2, 0, 3), (0, 0, 0, 5, 1, 2), (1, 1, 0, 9, 0, 0))
# (out from her nose, up from the water, how light) of what she blows, as it goes up and apart
BLOWN = {1: ((1, 1, 7), (2, 1, 6), (1, 2, 6), (3, 0, 6)), 2: ((2, 2, 7), (4, 1, 6), (3, 3, 6), (5, 3, 5), (1, 4, 5)),
         3: ((4, 4, 5), (6, 3, 5), (2, 5, 4), (5, 6, 4))}


def in_her_colours(beast):
    rgb, solid = parts_of(beast)
    out = rgb.copy()
    for step, colour in enumerate(HIDE):
        out[(rgb == np.round(np.asarray(IRON[step], float))).all(-1)] = colour

    for mark, colour in {**SUNNY, **HORNS}.items():
        out[(rgb == np.round(np.asarray(INKS[mark], float)[:3])).all(-1)] = colour

    return picture(out, solid)


def beast(breath, ear, nod=0):
    """Her head stands clear of her back, dark behind it."""
    body = placed((56, 36), [(ringed(drawn(BODY), INKS['0'], INKS['1']), 0, 8 + LIFT - breath)])

    whole = np.asarray(in_her_colours(placed((56, 36), [(body, 0, 0), (skull(ear), 21, nod)]))).copy()
    for (row, column), colour in EYE.items():
        whole[row + nod, column, :3] = colour

    return Image.fromarray(whole)


def lapped(own, breath, down):
    """How far down her hide shows at each column: the water laps up and down her flank, never in one line."""
    columns = np.arange(own.shape[1])
    lap = np.sin(columns * 0.42 + breath * 1.2) + np.sin(columns * 0.17 + 2) * 0.9

    return DRY - down + np.round(lap * 0.9).astype(int)


def rings(pixels, foot, turn, gone):
    """The water parts round her chest and her rump: a torn bright line where it meets her, then rings that
    go out from her, `gone` columns by now, longer and dimmer."""
    random = np.random.default_rng(turn + 4)
    x = 0
    while x < len(foot):
        long = int(random.integers(3, 9))
        for at in range(x, min(len(foot), x + long)):
            if foot[at] >= 0:
                pixels[foot[at], LEFT + at] = (*WATERS[7 if at < 9 or at > 46 else 6], 255)

        x += long + int(random.integers(2, 6))

    for wide, tall, tone, share in ((31, 3.4, 6, 0.75), (36, 6.4, 5, 0.5), (41, 9.6, 4, 0.34)):
        wide, tall = wide + gone * 0.35, tall + gone * 0.08
        for turned in np.arange(-0.12, np.pi + 0.12, 0.6 / wide):
            if np.sin(turned * 7 + turn * 0.8 + wide) > 1 - share * 2:
                column, row = round(LEFT + 27 + wide * np.cos(turned)), round(WATER + 1 + tall * np.sin(turned))
                if 0 <= column < WIDE and row < pixels.shape[0] and (abs(np.cos(turned)) > 0.62 or tall > 5):
                    pixels[row, column] = (*WATERS[tone], 255)


def blown(pixels, step):
    """Her breath over the water before her nose, a few drops of it in the sun."""
    for out, up, tone in BLOWN.get(step, ()):
        pixels[WATER - 1 - up, LEFT + 55 + out] = (*WATERS[tone], 255)


def mirrored(pixels, own, breath):
    """Her dark on the water, ten rows of it, slipping from side to side and torn by the ripples."""
    hide, deep = np.array((43, 68, 72)), WATERS[1]
    for down in range(1, 11):
        slip = round(1.5 * np.sin(down * 1.15 + breath * 0.9))
        for x in range(own.shape[1]):
            source = WATER - round(down * 1.7)
            column = x + slip
            if source < 0 or not (0 <= column < WIDE) or not own[source, x, 3]:
                continue

            if (x * 3 + down * down * 5) % 17 > down * 1.35:
                pixels[WATER + down, column] = (*(hide if down < 5 else deep), 255)


def buffalo(mood):
    breath, ear, down, gone, puff, *nod = MOODS[mood]
    own = np.asarray(beast(breath, ear, *nod)).copy()
    own[np.arange(own.shape[0])[:, None] >= lapped(own, breath, down)[None]] = 0
    whole = np.asarray(clear(WIDE, WATER + 13)).copy()
    top = WATER - DRY + down
    own = own[:whole.shape[0] - top]
    seen = own[..., 3] > 0
    whole[top:top + own.shape[0], LEFT:LEFT + own.shape[1]][seen] = own[seen]
    foot = np.where(seen.any(0), top + own.shape[0] - seen[::-1].argmax(0), -1)

    pixels = whole.copy()
    mirrored(pixels, whole, breath)
    pixels[whole[..., 3] > 0] = whole[whole[..., 3] > 0]
    rings(pixels, foot, mood % 6, gone)
    blown(pixels, puff)

    return Image.fromarray(pixels)
