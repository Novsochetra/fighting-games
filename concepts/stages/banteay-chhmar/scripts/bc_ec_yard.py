"""The Numbering Yard's pieces (`ya-`): the gantry with its amber lamps and its swinging block,
the sorted stones on their bearers, the thatched shed and the raiders' tarp shed, sand and sieve,
the hand truck on plank rails, jars, rope and tools.
"""
import math

import numpy as np
from PIL import Image

from bc_art import boxed, painting, trimmed
from bc_ec_common import fire_piece, painted
from bc_ec_lib import Brush, blank, given, rows_of, small

GANTRY_SCALE = 0.42


def gantry():
    """The ordered gantry, its posts a little taller, its lamps burning in three strengths."""
    whole = small(given('gantry').crop((0, 0, 430, 219)), GANTRY_SCALE, 24)
    tall = rows_of(whole, whole.height + 10, (whole.height - 30, whole.height - 12))
    frames = [glowing(tall, strength) for strength in (0, 1, 2, 1)]
    lit = [[18, 56], [tall.width - 19, 56]]

    return {'frames': frames, 'period': 8, 'lit': lit}


def glowing(picture, strength):
    values = np.asarray(picture).astype(int).copy()
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    height, width = red.shape
    flame = (red > 205) & (green > 120) & (blue < 170) & (values[..., 3] > 0)
    inside = np.zeros_like(flame)
    for left, top, right, bottom in ((0, height // 2 - 8, 36, height - 20),
                                     (width - 36, height // 2 - 8, width, height - 20)):
        inside[top:bottom, left:right] = True

    boost = (-14, 6, 22)[strength]
    for channel, share in enumerate((0.5, 1.0, 0.8)):
        values[..., channel][flame & inside] = np.clip(values[..., channel][flame & inside] + boost * share, 0, 255)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def sling():
    """The great block in its sling without the painted rope above. The painted slab carries a face,
    and no holy image hangs or swings: a plain dressed block is laid in its place under the ropes."""
    whole = small(trimmed(given('gantry').crop((478, 0, 677, 219))), 0.34, 24)
    top = round(whole.height * 0.57)
    canvas = Brush(whole.width, whole.height, 'yard', 12)
    canvas.stone(0, top, whole.width - 1, whole.height - 1, 3, wear=False)
    canvas.rect(4, top + 5, whole.width - 5, top + 5, 2)
    canvas.rect(4, top + 6, whole.width - 5, top + 6, 4)
    canvas.rect(4, whole.height - 7, whole.width - 5, whole.height - 7, 2)
    middle = (top + 6 + whole.height - 7) // 2
    for x in (whole.width * 2 // 5, whole.width // 2, whole.width * 3 // 5):
        canvas.poly([(x - 3, middle), (x, middle - 3), (x + 3, middle), (x, middle + 3)], 2)
        canvas.line([(x - 3, middle), (x, middle - 3)], 1)
        canvas.line([(x, middle + 3), (x + 3, middle)], 4)

    out = canvas.image.copy()
    out.alpha_composite(whole.crop((0, 0, whole.width, top + 1)))
    out.alpha_composite(wraps(whole.size, top))

    return trimmed(out)


def wraps(size, top):
    """The two ropes of the sling where they pass down the block's face and under it."""
    rope = Brush(size[0], size[1], 'rope', 8)
    for x, lean in ((size[0] * 23 // 100, -2), (size[0] * 77 // 100, 2)):
        for y in range(top - 1, size[1]):
            at = x + round(lean * (y - top) / (size[1] - top))
            rope.rect(at - 2, y, at + 1, y, 0)
            rope.rect(at - 1, y, at, y, 4 if (y + at) % 3 else 2)

        rope.rect(x - 3, top - 2, x + 2, top + 1, 0)
        rope.rect(x - 2, top - 1, x + 1, top, 4)

    return rope.image


def swung(block, offset, rope):
    canvas = blank(block.width + 40, rope + block.height)
    pivot = canvas.width // 2
    top = canvas.height - block.height - (1 if abs(offset) > 9 else 0)
    brush = Brush(canvas.width, canvas.height, 'rope')
    brush.rope([(pivot, 0), (pivot + offset, top + 2)], 2)
    canvas.alpha_composite(brush.image)
    canvas.alpha_composite(block, (pivot + offset - block.width // 2, top))

    return canvas


def swinging():
    """The block going through on a slow beat: hung from the sky, its rope from the screen's top."""
    block = sling()
    offsets = [round(14 * math.sin(math.tau * i / 10)) for i in range(10)]

    return {'frames': [swung(block, offset, 44) for offset in offsets], 'period': 9, 'hung': True}


def stacks():
    whole = given('stone-rows')
    boxes = ((0, 0, 85, 161), (102, 0, 197, 161), (212, 0, 307, 161), (323, 0, 402, 161), (420, 0, 520, 161))
    names = ('ya-stack-a', 'ya-stack-tall', 'ya-stack-tarp', 'ya-stack-low', 'ya-stack-b')
    out = {}
    for name, box in zip(names, boxes):
        out[name] = {'frames': [small(trimmed(whole.crop(box)), 0.56, 20)]}

    out['hide-stack'] = {'frames': [small(trimmed(whole.crop(boxes[2])), 0.59, 20)]}

    return out


def thing(name, box, scale, colours=20):
    """The largest thing inside a box of a painting, so a neighbour's leaves stay behind."""
    found = boxed(painting(name).crop(box))
    largest = max(found, key=lambda item: item[1].width * item[1].height)[1]

    return small(largest, scale, colours)


def sheds():
    return {
        'ya-shed': {'frames': [thing('yard-mid', (98, 108, 234, 201), 0.7)], 'behind': True},
        'ya-shed-tarp': {'frames': [thing('yard-mid', (398, 90, 526, 200), 0.56)], 'behind': True},
        'ya-block-pyramid': {'frames': [thing('yard-mid', (224, 100, 314, 200), 0.62)]},
    }


def sand_heap(width=44, height=24):
    """A heap of pale sand with a rounded crest, its lit flank to the upper left."""
    brush = Brush(width, height, 'sand', 21)
    top = width * 2 // 5
    for x in range(width):
        run = (top - x) / top if x < top else (x - top) / (width - 1 - top)
        tall = max(1, round((height - 1) * (0.5 + 0.5 * math.cos(math.pi * run)) ** 0.8))
        crest = height - tall
        brush.rect(x, crest, x, height - 1, 4 if x < top + 3 else 2)
        brush.dot(x, crest, 5 if x < top + 3 else 3)
        if x >= top + 3 and tall > 5:
            brush.rect(x, height - 1 - tall // 3, x, height - 1, 3)

    for _ in range(width * 2):
        x, y = brush.dice.randrange(2, width - 2), brush.dice.randrange(3, height - 1)
        if brush.image.getpixel((x, y))[3]:
            brush.dot(x, y, 3 if x < top else brush.dice.choice((1, 3, 4)))

    for x, y in ((top - 6, height - 3), (top + 9, height - 2), (width - 8, height - 2)):
        brush.rect(x, y, x + 1, y + 1, 1)
        brush.dot(x, y, 3)

    return brush.image


def round_sieve(size=19):
    """A wicker rim round a woven floor, leaning against the sand."""
    brush = Brush(size, size, 'rope', 5)
    brush.oval([0, 0, size - 1, size - 1], 0)
    brush.oval([1, 1, size - 2, size - 2], 3)
    brush.oval([2, 2, size - 4, size - 4], 4)
    brush.oval([4, 4, size - 5, size - 5], 1)
    brush.oval([5, 5, size - 6, size - 6], 2)
    for x in range(6, size - 6, 3):
        for y in range(6, size - 6, 3):
            brush.dot(x + (y % 2), y, 4)

    return brush.image


def sand_and_sieve():
    """A heap high enough to crouch behind, the sieve leaning on its flank."""
    canvas = blank(62, 39)
    canvas.alpha_composite(sand_heap(52, 39), (0, 0))
    canvas.alpha_composite(round_sieve(), (43, 20))

    return canvas


def sand():
    jar = painted('yard-near', 3, 0.55, 'timber')
    logs = painted('yard-near', 5, 0.68, 'timber')

    return {
        'hide-sand': {'frames': [sand_and_sieve()]},
        'ya-sand-heap': {'frames': [sand_heap(34, 18)]},
        'ya-sieve': {'frames': [round_sieve()]},
        'ya-jars': {'frames': [jar]},
        'ya-logs': {'frames': [logs]},
    }


def lamp_post():
    post = painted('yard-near', 4, 0.66, 'timber')
    spots = [(post.width - 6, 20)]

    return {'ya-lamp-post': fire_piece(post, spots)}


def truck():
    """A flat truck on two plank wheels carrying a plain stone."""
    brush = Brush(48, 24, 'timber', 9)
    brush.timber(2, 9, 45, 14, upright=False, base=3)
    brush.timber(4, 5, 7, 9, base=2)
    brush.timber(40, 5, 43, 9, base=2)
    for x in (12, 35):
        brush.oval([x - 7, 10, x + 7, 23], 0)
        brush.oval([x - 6, 11, x + 6, 22], 2)
        brush.oval([x - 5, 12, x + 3, 19], 3)
        brush.line([(x - 4, 17), (x + 4, 17)], 1)
        brush.line([(x, 13), (x, 21)], 1)
        brush.rect(x - 1, 16, x + 1, 18, 0)
        brush.dot(x - 1, 16, 5)

    stone = Brush(48, 24, 'yard', 4)
    stone.stone(11, 0, 35, 9, 3)
    stone.image.alpha_composite(brush.image)

    return stone.image


def rails(width=48):
    brush = Brush(width, 6, 'timber', 6)
    brush.timber(0, 0, width - 1, 2, upright=False, base=3)
    for x in range(2, width - 6, 14):
        brush.timber(x, 2, x + 6, 5, upright=False, base=2)

    return brush.image


TOOLS = (('ya-tools', 'tile-yard-dress-r2b', 4, 1.0, 'timber'),
         ('ya-pot', 'tile-yard-dress-r2b', 5, 0.85, 'timber'),
         ('ya-bag', 'tile-yard-dress-r2b', 7, 1.0, 'cloth'),
         ('ya-square', 'tile-yard-dress-r2b', 9, 0.8, 'bronze'),
         ('ya-basket-rope', 'tile-yard-dress-r2b', 11, 1.0, 'rope'),
         ('ya-rope-coil', 'tile-yard-dress', 10, 0.55, 'rope'),
         ('ya-wedges', 'tile-yard-dress', 4, 0.6, 'timber'),
         ('ya-bearers', 'tile-yard-dress', 0, 0.6, 'timber'),
         ('ya-planks', 'tile-yard-dress-r2b', 1, 0.9, 'timber'),
         ('ya-stool', 'tile-yard-dress', 7, 0.6, 'timber'),
         ('ya-jar', 'tile-yard-dress', 5, 0.6, 'timber'))


def things():
    out = {name: {'frames': [painted(source, index, scale, ramp)]}
           for name, source, index, scale, ramp in TOOLS}

    return {
        **out,
        'ya-truck': {'frames': [truck()]},
        'ya-rails': {'frames': [rails()]},
        'ya-tagged-block': {'frames': [tagged(34, 18, 3)]},
        'ya-tagged-block-b': {'frames': [tagged(24, 22, 5)]},
        'ya-crate-sheeted': {'frames': [painted('hide-yard', 2, 0.55)]},
    }


def tagged(width, height, seed):
    """A freshly cut block with a blank cloth tag on its string; no letters."""
    stone = Brush(width, height, 'yard', seed)
    stone.stone(0, 0, width - 1, height - 1, 3)
    canvas = stone.image
    brush = Brush(width, height, 'cloth', seed)
    x = width * 2 // 3
    brush.line([(x - 4, 1), (x, 5)], 1)
    brush.rect(x - 3, 5, x + 3, 13, 0)
    brush.rect(x - 2, 6, x + 2, 12, 4)
    brush.rect(x - 2, 6, x + 2, 6, 5)
    brush.dot(x, 7, 1)
    canvas.alpha_composite(brush.image)

    return canvas


def yard_pieces():
    return {'ya-gantry': {**gantry(), 'behind': True}, 'ya-swing-block': swinging(), **stacks(),
            **sheds(), **sand(), **lamp_post(), **things()}
