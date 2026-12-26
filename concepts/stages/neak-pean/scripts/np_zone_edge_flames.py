"""The small fires of Baray's Edge and what they light: the lamp in the culvert, the cook's fire on the dyke,
the candle in the spirit house. A light is no disc laid over things: it is the painted stone, turf or wood
itself again, warmer and brighter by three steps the nearer it lies.
"""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

import np_zone_edge_props as props
import np_zone_edge_stone as stones
from np_art import BACKDROPS, graded, painting, pieces
from np_settle import settled
from np_zone_edge_kit import LIGHT

FLAMES = 6
# how much brighter a pixel gets on each step, in the vault's dark and out in the morning, its tint, and the
# flame's own colour added to it
DARK = np.array([1, 1.3, 1.65, 2.15]), np.array([1.2, 0.92, 0.62]), np.array([22, 12, 3])
# the culvert's own, calmer than the cook's fire over it
LANTERN = np.array([1, 1.25, 1.5, 1.8]), np.array([1.1, 0.95, 0.72]), np.array([17, 11, 4])
FIRESIDE = np.array([1, 1.08, 1.25, 1.5]), np.array([1.16, 0.94, 0.7]), np.array([9, 4, 0])
DAY = np.array([1, 1.03, 1.08, 1.2]), np.array([1.08, 0.97, 0.84]), np.array([4, 1, 0])


def relit(pixels, steps, light=DAY):
    gain, tint, amber = light
    out = pixels.astype(float)
    warm = np.where(steps[..., None] > 0, tint, 1)
    out[..., :3] = out[..., :3] * gain[steps][..., None] * warm + amber * steps[..., None]

    return np.clip(out, 0, 255).round().astype(np.uint8)


def reach(shape, middle, half, courses=None):
    """Steps of light round a flame; on masonry each stone takes one step, whole, as its face is one plane."""
    ys, xs = np.mgrid[:shape[0], :shape[1]].astype(float)
    if courses:
        tall, wide = courses
        course = ys // tall
        aside = course % 2 * wide / 2 + course * 1.7
        xs = ((xs + aside) // wide + 0.5) * wide - aside
        ys = (course + 0.5) * tall

    far = np.hypot((xs - middle[0]) / half[0], (ys - middle[1]) / half[1])

    return (far < 1).astype(int) + (far < 0.7) + (far < 0.42)


@lru_cache(maxsize=None)
def fires(name_rows, wide=96):
    """A row of flames out of `rework/d-fires`, each with its foot on the last row of its picture."""
    sheet = painting(str(stones.REWORK / 'd-fires.png'), width=wide, colours=16)
    row = sheet.crop((0, name_rows[0], wide, name_rows[1]))

    return pieces(row, gap=3, smallest=6)


# the culvert's lamp in the picture of the dyke, and the hollow of the vault: middle and half its size
LAMP, VAULT = (86, 75), ((100, 88), (61, 28))
PATCH = (58, 57, 116, 104)
# the painted courses whose faces and joints the lamp brings out of the vault's dark: left, top in the wall's
# painting; and what is so light there without the lamp are streaks of rust, which it lights by one step only,
# and at its light's end by none
COURSES, RUST = (60, 34), 62


def masonry(shape):
    """How light each pixel of the painted courses is against the whole of them."""
    left, top = COURSES
    wall = np.asarray(stones.cut('e-wall', 512))[:, :, :3] @ LIGHT
    faces = wall[top:top + 48, left:left + 58]
    out = np.ones(shape)
    out[PATCH[1]:PATCH[1] + faces.shape[0], PATCH[0]:PATCH[0] + faces.shape[1]] = faces / faces.mean()

    return np.clip(out, 0.35, 1.5)


def bricks(frame):
    dyke = np.asarray(Image.open(BACKDROPS / 'dress/ed-dyke-b.png').convert('RGBA'))
    ys, xs = np.mgrid[:dyke.shape[0], :dyke.shape[1]]
    inside = np.hypot((xs - VAULT[0][0]) / VAULT[1][0], np.minimum(ys - VAULT[0][1], 0) / VAULT[1][1]) < 1
    wide = [27, 28, 26, 27][frame]
    steps = reach(dyke.shape[:2], LAMP, (wide, wide * 0.8), courses=(5, 9)) * inside
    steps = np.where(dyke[..., :3] @ LIGHT > RUST, np.minimum(steps // 2, 1), steps)
    out = relit(dyke, steps, LANTERN)
    faces = 1 + (masonry(steps.shape) - 1) * np.array([0, 0.45, 0.75, 0.9])[steps]
    out[..., :3] = np.clip(out[..., :3] * faces[..., None], 0, 255).round()
    out[(steps == 0) | (dyke[..., 3] == 0)] = 0
    left, top, right, foot = PATCH

    return settled(Image.fromarray(out[top:foot, left:right]))


PANES = np.array([(150, 74, 30), (226, 122, 48), (250, 172, 82), (255, 222, 146)])


def burning():
    """The hung lamp with its light on: the painter's own panes, tone for tone in the flame's colours."""
    pixels = np.asarray(props.lamp()).copy()
    # a crumb of the arm it hung from
    pixels[:3, :4] = 0
    tone = pixels[..., :3] @ LIGHT
    pane = np.zeros(tone.shape, bool)
    pane[8:18, 1:11] = tone[8:18, 1:11] > 62
    pixels[pane, :3] = PANES[np.digitize(tone[pane], [92, 124, 160])]

    return Image.fromarray(pixels)


# the pot hangs so many rows higher than it is painted, clear of the flames
HIGHER, HANGS = 3, [(slice(17, 20), slice(15, 20)), (slice(20, 25), slice(13, 23)), (slice(25, 34), slice(12, 24))]
FIRE, HEARTH = (18, 40), (18, 37)


@lru_cache(maxsize=None)
def tripod():
    """The cook's tripod with its ring of stones, and apart from it the pot with its hook."""
    sheet = pieces(stones.cut('edge-props', 166, 36), smallest=50)
    frame = np.asarray(graded(sheet[props.TRIPOD], **props.BROWN)).copy()
    pot = np.zeros_like(frame)
    for rows, columns in HANGS:
        pot[rows, columns] = frame[rows, columns]
        frame[rows, columns] = 0

    return frame, np.roll(pot, -HIGHER, axis=0)


def hearth(frame):
    stand, pot = tripod()
    flame = fires((6, 24), 110)[frame]
    out = Image.fromarray(relit(stand, reach(stand.shape[:2], HEARTH, (18, 17)), FIRESIDE))
    out.alpha_composite(flame, (FIRE[0] - flame.width // 2, FIRE[1] - flame.height))
    out.alpha_composite(Image.fromarray(relit(pot, reach(pot.shape[:2], HEARTH, (15, 13)), FIRESIDE)))

    return out


# where the cook's fire stands on the turf, a column and a row of the dyke's picture
GROUND, POOL = (135, 42), (34, 12)


def lit_turf(frame):
    dyke = np.asarray(Image.open(BACKDROPS / 'dress/ed-dyke-b.png').convert('RGBA'))
    # ragged as the blades are, or it is a patch with two upright ends
    ragged = np.random.default_rng(5).uniform(0.8, 1.2, dyke.shape[1])
    wide = np.array([24, 25, 27, 26, 25, 24])[frame] * ragged
    steps = np.minimum(reach(dyke.shape[:2], GROUND, (wide, 10)), 2)
    out = relit(dyke, steps)
    out[(steps == 0) | (dyke[..., 3] == 0)] = 0
    x, row = GROUND

    return settled(Image.fromarray(out[row - POOL[1]:row + POOL[1], x - POOL[0]:x + POOL[0]]))


# the dark room of the spirit house: the foot of a candle on its floor, and how far that lights its wood
FLOOR, ROOM = (15, 32), (7, 9)


def candle(house, frame):
    """One small candle burning in the room of the spirit house, the wood round it warm."""
    flame = fires((49, 59))[frame]
    steps = reach((house.height, house.width), (FLOOR[0], FLOOR[1] - 4), ROOM)
    steps[FLOOR[1] + 3:] = 0
    pixels = np.asarray(house)
    # its jambs stand in the day already, only the room is dark
    day = (pixels[..., :3] @ LIGHT > 48)[..., None]
    out = Image.fromarray(np.where(day, relit(pixels, np.minimum(steps, 2), FIRESIDE), relit(pixels, steps, DARK)))
    out.alpha_composite(flame, (FLOOR[0] - flame.width // 2, FLOOR[1] - flame.height))

    return out


PICTURES = {
    **{f'dress/ed-glow-lamp-{i}': partial(bricks, i) for i in range(4)},
    'dress/ed-lamp-hung': burning,
    **{f'dress/ed-hearth-{i}': partial(hearth, i) for i in range(FLAMES)},
    **{f'dress/ed-hearth-glow-{i}': partial(lit_turf, i) for i in range(FLAMES)},
}
