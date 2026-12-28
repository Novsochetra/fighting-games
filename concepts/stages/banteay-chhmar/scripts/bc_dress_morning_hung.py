"""Lamps and fires with flames of their own, offerings, and what hangs from a ledge or a beam:
roots, creepers, a garland, a swallow's nest.
"""
import numpy as np
from PIL import Image, ImageDraw

from bc_dress_morning_tools import WOOD, canvas, cut, finished, hexed, mirrored, pole, sized, stack


def flicker(picture, spots, beats=4):
    """Frames of a lamp: at each spot a flame of its own, leaning and leaping."""
    frames = []
    for beat in range(beats):
        frame = picture.copy()
        pen = ImageDraw.Draw(frame)
        for i, (x, y) in enumerate(spots):
            step = (beat + i) % 4
            tall, lean = (5, 3, 6, 4)[step], (0, 1, 0, -1)[step]
            pen.polygon([(x - 1, y), (x + 1, y), (x + lean, y - tall)], fill=hexed('#e8641c'))
            pen.line([(x, y), (x, y - tall // 2)], fill=hexed('#ffc838'))
            pen.point((x, y - 1), fill=hexed('#fff4c0'))

        frames.append(finished(frame))

    return frames


def raised(picture, room):
    """The same thing with clear rows over it, for a flame to stand in."""
    return stack(picture.width, picture.height + room, [(picture, 0, room)])


def topped(picture, share):
    """The painted flame cut off the lamp: what of the top rows is yellow or orange goes."""
    values = np.asarray(picture).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    flame = (red > 200) & (green > 90) & (blue < 140)
    flame[int(picture.height * share):] = False
    values[flame] = 0

    return Image.fromarray(values, 'RGBA')


def lamps():
    stand = sized(cut('lamps', 0), height=34)
    torch = sized(cut('lamps', 5), height=36)
    candle = sized(cut('lamps', 6), height=22)

    return {
        'br-lamp-stand': flicker(raised(topped(stand, 0.3), 4), [(stand.width // 2, 12)]),
        'br-brazier': flicker(raised(topped(torch, 0.4), 6), [(torch.width // 2 - 3, 14), (torch.width // 2 + 2, 13)]),
        'br-candle-stand': flicker(raised(topped(candle, 0.3), 3), [(candle.width // 2, 8)]),
    }


def hung_lamp(chain):
    """A bronze lamp on its chain from a beam."""
    lamp = sized(cut('lamps', 2), height=24)
    picture, pen = canvas(lamp.width, chain + lamp.height)
    for y in range(chain + 3):
        pen.point((lamp.width // 2, y), fill=hexed('#c49448' if y % 3 else '#5a3a2c'))

    picture.alpha_composite(lamp, (0, chain))

    return flicker(picture, [(lamp.width // 2, chain + lamp.height // 2 + 3)])


def offerings():
    spots = ((1, 'br-lamp-bowls', 13), (2, 'br-candle-block', 24), (3, 'br-incense-jar', 30), (4, 'br-lotus-bowl', 20),
             (6, 'br-cairn', 26), (7, 'br-lamp-row', 9), (8, 'br-marigold-pot', 22))
    out = {name: [finished(sized(cut('dress-offerings', index), height=height))] for index, name, height in spots}
    row = out['br-lamp-row'][0]
    out['br-lamp-row'] = flicker(raised(row, 4), [(row.width * share // 100, 6) for share in (12, 37, 63, 88)])

    return out


def root_strand(pen, x, long, sway, inks=('#3a2420', '#8a5c3c', '#c89460')):
    points = [(x, 0), (x + sway, long // 3), (x - 1, long * 2 // 3), (x + sway // 2 + 1, long)]
    pen.line(points, fill=hexed(inks[0]), width=2)
    pen.line([(px - 1, py) for px, py in points[:3]], fill=hexed(inks[1]))
    pen.point((x, 1), fill=hexed(inks[2]))


def leaves_on(pen, x, y, side, inks=('#23413a', '#4c6a3a', '#9aa844')):
    """One heart-shaped leaf off the stem, to the left or the right."""
    at = x + side * 3
    pen.line([(x, y - 1), (at, y)], fill=hexed(inks[0]))
    pen.polygon([(at - 2, y), (at, y - 1), (at + 2, y), (at + side, y + 3)], fill=hexed(inks[1]))
    pen.line([(at - 1, y), (at, y)], fill=hexed(inks[2]))


def roots(width, strands, seed):
    chance = np.random.default_rng(seed)
    picture, pen = canvas(width, max(long for _, long in strands) + 2)
    pen.rectangle((0, 0, width - 1, 2), fill=hexed('#5a3428'))
    for x, long in strands:
        root_strand(pen, x, long, int(chance.integers(-3, 4)))
        if long > 16:
            root_strand(pen, x + 3, long // 2, int(chance.integers(-3, 4)))

    return [finished(picture)]


def creeper(width, strands):
    """Trailing green, two frames as the air moves it: no two strands leaf alike."""
    chance = np.random.default_rng(width)
    plans = []
    for x, long in strands:
        steps = np.cumsum(chance.integers(3, 6, long // 3))
        plans.append((x, long, int(chance.integers(-2, 3)), [int(step) for step in steps if step < long]))

    frames = []
    for beat in (0, 1):
        picture, pen = canvas(width + 4, max(long for _, long in strands) + 5)
        for x, long, bend, at in plans:
            path = [(x + 2, 0), (x + 2 + bend, long // 2), (x + 2 + bend // 2 + beat, long)]
            pen.line(path, fill=hexed('#34524a'))
            for i, y in enumerate(at):
                lean = bend * y * 2 // long if y < long // 2 else bend + beat
                leaves_on(pen, x + 2 + lean, y, (-1) ** (i + x))

            leaves_on(pen, x + 2 + bend // 2 + beat, long, 0)

        pen.line([(1, 0), (width, 0)], fill=hexed('#23413a'), width=2)
        for x in range(2, width - 2, 4):
            leaves_on(pen, x, int(chance.integers(1, 3)), 0)

        frames.append(finished(picture))

    return frames


def garland(width, sag):
    """Marigolds threaded and hung in a swag, a tassel at each end."""
    picture, pen = canvas(width, sag + 14)
    for x in range(2, width - 3, 3):
        share = x / (width - 1)
        y = int(4 * sag * share * (1 - share)) + 1
        pen.ellipse((x - 1, y, x + 2, y + 3), fill=hexed('#f0901c'), outline=hexed('#8c3418'))
        pen.point((x, y + 1), fill=hexed('#ffd040'))

    for x in (2, width - 4):
        pen.line([(x, 1), (x, 8)], fill=hexed('#e8e0b0'))
        pen.ellipse((x - 1, 8, x + 2, 11), fill=hexed('#f4f0d8'), outline=hexed('#8c8460'))
        pen.line([(x, 11), (x, 13)], fill=hexed('#d8382c'))

    return [finished(picture)]


def young_mouth(pen, x, y, gape):
    pen.ellipse((x, y, x + 5, y + 5), fill=hexed('#2c3050'), outline=hexed('#141420'))
    pen.line([(x + 1, y + 3), (x + 4, y + 3)], fill=hexed('#c8603c'))
    pen.point((x + 1, y + 1), fill=hexed('#f0ece0'))
    pen.polygon([(x + 2, y + 1), (x + 4, y - gape), (x + 6, y + 1)], fill=hexed('#f8c838'))


def nest():
    """A mud nest under a beam, three young mouths in it that open as the mother nears."""
    frames = []
    for beat in (0, 1):
        picture, pen = canvas(30, 22)
        pole(pen, [(0, 2), (29, 2)], WOOD, 3)
        for i, x in enumerate((6, 12, 18)):
            young_mouth(pen, x, 4 + (beat + i) % 2, 1 + (beat + i) % 2)

        pen.pieslice((4, -1, 26, 17), 0, 180, fill=hexed('#96684a'), outline=hexed('#3a241c'))
        for x, y in ((8, 11), (13, 13), (18, 11), (22, 10), (11, 14), (16, 15), (6, 9), (20, 14)):
            pen.line([(x, y), (x + 1, y)], fill=hexed('#c8a07c' if x < 15 else '#6c4434'))

        frames.append(finished(picture))

    return frames


def swallows():
    pair = cut('life-birds', 9).crop((0, 0, 58, 19))
    pair = sized(pair, height=9)

    return [finished(pair), finished(mirrored(pair))]


def hanging():
    return {
        'br-roots': roots(34, ((3, 30), (9, 18), (17, 38), (24, 14), (30, 24)), 3),
        'br-roots-short': roots(24, ((3, 16), (10, 22), (19, 11)), 5),
        'br-creeper': creeper(28, ((4, 26), (13, 40), (22, 18))),
        'cw-creeper': creeper(36, ((3, 16), (11, 30), (20, 22), (31, 36))),
        'br-garland': garland(40, 9),
        'br-swallow-nest': nest(),
        'br-lamp-hung': hung_lamp(16),
        'cw-lamp-hung': hung_lamp(30),
        'br-swallows': swallows(),
    }


def pieces():
    return {**lamps(), **offerings(), **hanging()}
