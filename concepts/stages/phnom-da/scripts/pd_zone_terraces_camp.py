"""What the raiders have of their own on the gate terrace: the piece of the old wall they sit on, level under its
sandstone coping, their tarp tied along its face; and on their scaffold the masons' pail with its cut bamboo."""
import numpy as np
from PIL import Image

from pd_kit_matter import ramp
from pd_kit_terrace import BRICK
from pd_rides_hoist import HEMP
from pd_zone_terraces_bamboo import BAMBOO
from pd_zone_terraces_dressing import band
from pd_zone_terraces_openings import broken, rests
from pd_zone_terraces_wall import GOLD, GROUND, Wall, shifted
from pd_zone_terraces_weather import drips, moss

# in the zone: from its left end, on ground this high, its walked top there
CAMP = dict(left=840, right=896, foot=64, top=104)
WALKED = (840, 888)
COPING = 6
# where the tarp's own picture lies in the wall's, and where it is tied
TARP_AT = (-2, 5)
TIES = (15, 35)
SHADE = (32, 21, 21)


def bare_wall():
    """Whole bricks, their ends long and short by the doorway, gone in steps toward the hearth."""
    wall = Wall(CAMP['left'], CAMP['right'], [(-99, CAMP['top'])], foot=CAMP['foot'], seed=44)
    line = np.interp(wall.x, (840, 888, 889, 896), (104, 104, 95, 86))
    broken(wall, GROUND - wall.row > line, 0.5)
    rests(wall, wall.x < CAMP['right'])
    short = np.random.default_rng(6).choice((0, 0, 1, 2, 3), wall.course().max() + 1)[wall.course()]
    wall.solid &= (wall.x >= CAMP['left'] + short) | (GROUND - wall.row <= 80)
    left, right = WALKED
    wall.solid |= (wall.x >= left + 1) & (wall.x < right - 1) & (wall.under >= 0) & (wall.under < COPING + 4)
    wall.lay(wall.solid & ~shifted(wall.solid, (0, 1)), np.full(wall.solid.shape, 2.2), GOLD, 0.45)
    drips(wall, 845, 95, 7, 20)
    band(wall, left, right, CAMP['top'], COPING, gold=0.5)
    moss(wall, [(843, 104, 4, 5), (882, 104, 3, 3)])
    picture = wall.picture()

    return np.asarray(picture)[-(CAMP['top'] - CAMP['foot'] + 2):].copy()


def camp_wall(tarp):
    """The tarp hangs in the coping's shade, its own on the bricks; its foot stirs, its ties do not."""
    pixels = bare_wall()
    out = np.zeros((pixels.shape[0] + 2, pixels.shape[1], 4), np.uint8)
    out[:pixels.shape[0]] = pixels
    cloth = np.zeros_like(out)
    left, top = TARP_AT
    hung = np.asarray(tarp)[:out.shape[0] - top, -left:]
    cloth[top:top + hung.shape[0], :hung.shape[1]] = hung
    here = cloth[..., 3] > 0
    cast = shifted(here, (2, 2)) & ~here & (out[..., 3] > 0)
    out[cast, :3] = (out[cast, :3] * 0.6).astype(np.uint8)
    out[here] = cloth[here]
    for x in TIES:
        tied(out, x)
    under = out[pixels.shape[0] - 1, :, 3] > 0
    out[-2, under], out[-1, under] = (*SHADE, 150), (*SHADE, 80)

    return Image.fromarray(out)


def tied(out, x):
    """A turn of hemp over the coping, from the cloth's hem."""
    for row in range(1, 2 + COPING + 4):
        out[row, x], out[row, x + 1] = (*HEMP[4 if row < 4 else 3], 255), (*HEMP[1], 255)
    out[2 + COPING + 3, x - 1:x + 3] = (*HEMP[2], 255)


OUTLINE = (30, 24, 24)
# `#` outline, a to d the staves from their lit side to their shade, `=` the hoop, `r` the rope handle
PAIL = (
    '....rrrr....', '..rr....rr..', '.r........r.', '.r........r.', '############', '#aabbbbccd#.', '#aabbbccdd#.', '#==========.',
    '#aabbbccdd#.', '.#abbbccd#..', '.#abbbccd#..', '.#=======#..', '.#abbccdd#..', '..########..',
)
WOOD = dict(a='#d9b382', b='#b98a58', c='#916438', d='#6a4527', r='#c9a25e')
WOOD['='] = '#6f6a62'
# the offcuts lying against it: [left, row, how long, how thick], a cut end of each toward us
CUTS = ((11, 9, 13, 4), (13, 5, 9, 4))


def offcut(pixels, left, top, long, thick):
    """A length of bamboo lying down, its node near one end, its open end dark in a pale ring."""
    for row in range(-1, thick + 1):
        for x in range(-1, long + 1):
            edge = row in (-1, thick) or x in (-1, long)
            if edge and row in (-1, thick) and x in (-1, long):
                continue
            tone = (5, 4, 3, 2)[min(max(row, 0), 3)] - (x == long // 3) * 2
            pixels[top + row, left + x] = (*(OUTLINE if edge else BAMBOO[tone].astype(int)), 255)
    pixels[top + 1:top + thick - 1, left + long - 1] = (*BRICK[0].astype(int), 255)


def pail():
    """14 rows over the planks: a coopered pail with a rope handle, two offcuts of bamboo by it."""
    pixels = np.zeros((len(PAIL) + 2, 27, 4), np.uint8)
    for left, top, long, thick in CUTS:
        offcut(pixels, left, top, long, thick)
    for row, line in enumerate(PAIL):
        for x, mark in enumerate(line):
            if mark != '.':
                pixels[row, x] = (*(OUTLINE if mark == '#' else ramp(WOOD[mark])[0].astype(int)), 255)
    under = pixels[len(PAIL) - 1, :, 3] > 0
    pixels[len(PAIL), under], pixels[len(PAIL) + 1, under] = (*SHADE, 150), (*SHADE, 80)

    return Image.fromarray(pixels)
