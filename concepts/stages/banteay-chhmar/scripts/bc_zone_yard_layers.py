"""What stands behind and before the Numbering Yard, drawn again in fewer things, each plane a step paler
and bluer than the one before it, so that the play plane is the only strong one: `yard-dusk-heap`, `-mid`,
`-near` and `-front`. The ordered stacks and the great fig are the first layers' own, in other ramps.

Lanterns there are small and crisp: two flat rings of light round each and a pool on the ground under it.
Between the columns a hero sees through the crane, the wheel and the gantry the near plane stays low.
"""
import numpy as np
from PIL import ImageDraw

import bc_layers_temple_yard as first
from bc_art import BACKDROPS, save
from bc_art import pieces as cut
from bc_ec_lib import given
from bc_layers_temple_fronts import NAMES
from bc_layers_temple_growth import bush, grass
from bc_layers_temple_kit import by_light, canvas, field, flipped, image, pixels, put, smaller
from bc_layers_temple_read import asked

NEAR = {'stone': [(70, 91, 109), (88, 107, 121), (109, 124, 133), (134, 143, 144), (170, 170, 158)],
        'wood': [(58, 72, 86), (86, 87, 88), (116, 105, 94), (150, 131, 106)],
        'cloth': [(74, 95, 103), (94, 112, 111), (117, 130, 121), (146, 151, 134)],
        'straw': [(92, 102, 104), (122, 122, 110), (152, 145, 120), (180, 168, 134)],
        'sand': [(88, 103, 114), (108, 117, 120), (132, 135, 130), (160, 156, 142)]}
MID = {'stone': [(78, 99, 119), (91, 111, 128), (107, 124, 136), (126, 138, 143), (156, 158, 151)],
       'wood': [(66, 82, 98), (86, 93, 100), (112, 108, 102), (142, 126, 110)],
       'leaf': [(64, 86, 103), (75, 98, 110), (90, 111, 116), (111, 127, 122)]}
FRONT = [(30, 45, 60), (42, 60, 75), (62, 79, 88), (104, 106, 98)]
AMBER, FLAME = (255, 190, 104), (255, 236, 180)


def lantern(out, x, y, ramp, radius):
    """A cage of seven by nine that hangs at x, y, in two round rings of light."""
    down, across = np.mgrid[-radius:radius + 1, -radius:radius + 1]
    away = np.hypot(down, across) / radius
    ring = np.zeros((*away.shape, 4), np.uint8)
    for share, strength in ((1, 26), (0.66, 40), (0.36, 74)):
        ring[away <= share] = (*AMBER, strength)
    out.alpha_composite(image(ring), (x - radius, y + 1 - radius))

    draw = ImageDraw.Draw(out)
    draw.rectangle((x - 2, y - 2, x + 2, y + 4), fill=(*ramp[0], 255))
    draw.rectangle((x - 1, y - 1, x + 1, y + 3), fill=(*FLAME, 255))
    draw.point((x - 1, y - 1), fill=(*AMBER, 255))
    draw.line((x - 3, y - 2, x + 3, y - 2), fill=(*ramp[2], 255))
    draw.line((x - 1, y - 3, x + 1, y - 3), fill=(*ramp[2], 255))


def pool(out, x, y, wide):
    """Its light on the ground: two flat ovals, only where there is ground."""
    values = pixels(out).astype(float)
    down, across = np.mgrid[:values.shape[0], :values.shape[1]]
    away = np.hypot((across - x) / wide, (down - y) / (wide * 0.2))
    for share, strength in ((1, 0.12), (0.6, 0.16)):
        lit = (away <= share) & (values[..., 3] == 255) & (down >= y - 3)
        values[lit, :3] += (np.array(AMBER) - values[lit, :3]) * strength

    return image(values.round().astype(np.uint8))


def lamp_post(out, x, foot, tall, ramp, turned=False):
    draw, side = ImageDraw.Draw(out), -1 if turned else 1
    top = foot - tall
    draw.line((x, top, x, foot), fill=(*ramp[1], 255), width=2)
    draw.line((x - 1, top, x - 1, foot), fill=(*ramp[3], 255))
    draw.line((x, top + 3, x + 12 * side, top + 3), fill=(*ramp[2], 255))
    draw.line((x, top + 9, x + 6 * side, top + 3), fill=(*ramp[1], 255))
    draw.line((x + 11 * side, top + 4, x + 11 * side, top + 7), fill=(*ramp[1], 255))
    lantern(out, x + 11 * side, top + 11, ramp, 12 if tall > 50 else 9)

    return pool(out, x + 11 * side, foot + 3, 34 if tall > 50 else 22)


def floor(width, base, ramp, seed):
    """Trodden sand to the picture's foot: long flat drifts, wider toward the eye, a stone here and there."""
    values = pixels(first.mid_ground(width, base, ramp, seed))
    solid = values[..., 3] > 0
    rows = np.arange(216)[:, None]
    down = rows - base
    values[solid & (down > 3), :3] = ramp[1]
    drift = field((216, width), (70, 4), seed + 9) + (field((216, width), (18, 2), seed + 10) - 0.5) * 0.5
    values[solid & (down > 3) & (drift > 0.86), :3] = between(ramp[1], ramp[2])
    values[solid & (down > 3) & (drift < 0.2), :3] = between(ramp[1], ramp[0])
    values[solid & (down >= 0) & (down <= 2), :3] = ramp[2]
    values[solid & (down == 0) & (drift > 0.4), :3] = ramp[3]

    return image(values)


def between(one, other):
    return [(from_one + from_other) // 2 for from_one, from_other in zip(one, other)]


def rounded(values, middle, reach, seed):
    """A crown's cut side worn round and ragged; `reach` is how far it goes to the right and down."""
    height, width = values.shape[:2]
    down, across = np.mgrid[:height, :width]
    away = np.hypot(np.clip(across - middle[0], 0, None) / reach[0], np.clip(down - middle[1], 0, None) / reach[1])
    ragged = (field((height, width), (7, 5), seed) - 0.5) * 0.3 + (field((height, width), 2.2, seed + 1) - 0.5) * 0.14
    values[(away + ragged > 1) & (across > middle[0])] = 0

    return values


def heap():
    """Its tree ends in leaves, and somebody has left lamps on the way up its side."""
    values = pixels(first.yard_heap())
    values[:122, 380:470] = rounded(values[:122, 380:470].copy(), (18, 34), (58, 74), 5)
    out = image(values)
    for x, wide, tall, foot in ((428, 58, 52, 118), (452, 60, 46, 132)):
        behind = canvas(out.width)
        put(behind, bush(wide, tall, first.HEAP_TREE, 40 + x), x, foot)
        behind.alpha_composite(out)
        out = behind

    ramp = [(58, 74, 88), (78, 90, 96), (110, 112, 106), (140, 134, 116)]
    for x, lift in ((47, 5), (71, 5), (84, 5), (118, 6), (133, 5)):
        lantern(out, x, int(215 - (x - 9) * 0.709) - lift - 5, ramp, 7)

    return out


def fig():
    values = pixels(first.fig())
    values[:80, 128:] = rounded(values[:80, 128:].copy(), (24, 38), (50, 36), 9)

    return image(values)


def stacks(ramps):
    return first.stacks(ramps['stone'], ramps['wood'], ramps.get('cloth') or ramps.get('leaf'))


def mid():
    """A second yard farther off: the shed, a hoist at its work, the great fig over the end."""
    out = floor(700, 141, MID['stone'][:4], 51)
    heaped = {name: smaller(piece, height=int(piece.height * 0.54)) for name, piece in stacks(MID).items()}
    slab = first.stack(26, 1, MID['stone'], 3).crop((0, 0, 26, 14))
    tree = by_dusk(fig())
    put(out, tree, 498, 154)
    for name, x, foot, turned in [('low', -10, 147, 0), ('little', 140, 148, 0), ('wide', 206, 147, 0), ('tall', 352, 148, 0), ('little', 470, 149, 1), ('little', 650, 150, 0)]:
        put(out, flipped(heaped[name]) if turned else heaped[name], x, foot)

    put(out, first.crane(66, 26, MID['wood'][1:]), 40, 147)
    put(out, first.crane(100, 38, MID['wood'][1:], slab), 396, 147)
    put(out, smaller(first.shed(MID['wood'], MID['stone']), height=54), 276, 151)
    for x, tall, turned in [(112, 42, 0), (344, 38, 1), (640, 40, 0)]:
        out = lamp_post(out, x, 149, tall, MID['wood'], turned)

    return out


def by_dusk(tree):
    """The fig in the plane's own three leaf tones, its trunk paler than its leaves."""
    values = pixels(tree)
    toward = np.array([112, 134, 148])
    solid = values[..., 3] > 0
    values[solid, :3] = (values[solid, :3] * 0.74 + toward * 0.26).round()

    return image(values)


def near():
    """Low things under the sun, behind the crane's opening, the wheel and inside the gantry."""
    out = floor(930, 147, NEAR['sand'], 61)
    big = stacks(NEAR)
    for name, x, foot, turned, scale in [('little', 6, 152, 0, 0.9), ('tarp', 322, 153, 0, 0.72), ('little', 560, 153, 1, 0.8), ('wide', 800, 153, 1, 1)]:
        piece = big[name] if scale == 1 else smaller(big[name], height=int(big[name].height * scale))
        put(out, flipped(piece) if turned else piece, x, foot)

    source = given('block-heaps', 542)
    for left, right, x, turned in [(312, 427, 154, 0), (0, 74, 420, 0), (206, 299, 676, 1)]:
        piece = by_light(source.crop((left, 0, right, source.height)), NEAR['stone'], (58, 92, 122, 156))
        put(out, flipped(piece) if turned else piece, x, 154)

    for x, tall, turned in [(292, 64, 0), (532, 58, 1), (786, 66, 1)]:
        out = lamp_post(out, x, 153, tall, NEAR['wood'], turned)

    for x in (24, 98, 141, 268, 281, 404, 512, 640, 662, 770, 905):
        put(out, grass(9 + x % 8, 7, NEAR['straw'], 370 + x), x, 154)

    return out


def front():
    """Close to the eye and in its own shade: what masons leave lying, and the dry grass."""
    out = canvas(1330)
    heaps, things, plants = given('block-heaps', 542), given('mason-things'), dict(zip(NAMES, cut(asked('front-plants'), smallest=40)))
    marks = [(heaps.crop((0, 0, 74, 79)), 74, 236, 0), (plants['grass'], 30, 240, 0), (heaps.crop((440, 0, 531, 79)), 396, 262, 1),
             (plants['grass'], 604, 242, 1), (heaps.crop((312, 0, 427, 79)), 760, 240, 0), (plants['grass'], 1130, 240, 0),
             (things.crop((269, 2, 328, 55)), 1226, 242, 0), (plants['fern'], 1296, 240, 1)]
    for piece, x, foot, turned in marks:
        dark = by_light(piece, FRONT, (70, 112, 158))
        put(out, flipped(dark) if turned else dark, x, foot)

    return out


def build():
    for name, picture in {'heap': heap(), 'mid': mid(), 'near': near(), 'front': front()}.items():
        save(picture, BACKDROPS / f'yard-dusk-{name}.png')
        print(name, picture.size)
