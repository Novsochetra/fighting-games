"""What burns in the Ravine: the candles left for the tower in the cavern under it, on a step of bare brick, the
cavern's own shade that opens round them, the pool they lay on the straw, and the raiders' fire bowl, its clay
dark against its own flame. The glows (`fx/ra-glow*.png`) go down in clean steps, with no pattern in them.
"""
import numpy as np
from PIL import Image, ImageDraw

from sp_dress_kit import grounded
from sp_lamps import BOWL, lit, painted_flames, same_size, with_flame
from sp_layers_west_kit import image

WAX, WAX_LIT, WAX_SHADE = (246, 212, 150), (255, 242, 200), (204, 146, 92)
BRICK, BRICK_LIT, BRICK_LOW, JOINT = (176, 106, 68), (244, 188, 118), (120, 72, 56), (58, 44, 46)
COOL, AMBER = np.array([20, 46, 60], float), np.array([255, 178, 88], float)
POOL = np.array([255, 208, 124], float)
# (x, how tall) of each candle
CANDLES = [(4, 4), (8, 8), (13, 6), (17, 11), (22, 7), (26, 9), (31, 5)]
CLAY = {'L': (170, 104, 70), 'l': (122, 72, 56), 'm': (92, 56, 50), 'd': (64, 44, 46), 'D': (42, 38, 46),
        'k': (74, 34, 34), 'o': (255, 142, 48), 'p': (96, 66, 52), 'P': (44, 40, 48)}


def candles():
    out = Image.new('RGBA', (38, 22))
    draw = ImageDraw.Draw(out)
    for row, (left, right) in enumerate(((3, 34), (0, 37))):
        top = 13 + row * 4
        draw.rectangle((left, top, right, top + 3), fill=(*BRICK, 255))
        draw.line((left, top, right, top), fill=(*BRICK_LIT, 255))
        draw.line((left, top + 3, right, top + 3), fill=(*BRICK_LOW, 255))
        for x in range(left + 7 - row * 4, right, 9):
            draw.line((x, top + 1, x, top + 3), fill=(*JOINT, 255))

    wicks = []
    for x, tall in CANDLES:
        top = 13 - tall
        draw.rectangle((x, top, x + 2, 12), fill=(*WAX, 255))
        draw.line((x + 2, top + 1, x + 2, 12), fill=(*WAX_SHADE, 255))
        draw.line((x, top, x, top + tall // 2), fill=(*WAX_LIT, 255))
        # wax run down over the brick
        draw.point([(x + 1, 13), (x + 1, 14)], fill=(*WAX_LIT, 255))
        wicks.append((x + 1, top - 1))

    return grounded(out, 'no', 'ra-candles', thick=0), [(x + 3, y) for x, y in wicks]


def stepped(share, levels):
    return np.floor(np.clip(share, 0, 1) * levels) / levels


def relief(wide, tall, seed):
    """how much nearer or farther from a lamp each stone of a rough wall seems, course by course: one that stands out
    takes the light on its upper edge, one that lies back takes none so soon"""
    chance, out = np.random.default_rng(seed), np.zeros((tall, wide))
    y = -int(chance.integers(0, 4))
    while y < tall:
        high, x = int(chance.integers(5, 9)), -int(chance.integers(0, 9))
        while x < wide:
            long, back = int(chance.integers(8, 17)), chance.choice((-0.2, -0.08, 0.06, 0.16, 0.26))
            for i in range(max(0, x), min(wide, x + long)):
                # its corners are gone, so no stone of it is a square
                gone = max(0, 2 - min(i - x, x + long - 1 - i))
                top, foot = max(0, y + gone), max(0, min(tall, y + high - (i * 3 // 5 + y) % 2))
                out[top:foot, i] = back
                out[top:min(foot, top + 1), i] = back - 0.24
                out[max(top, foot - 1):foot, i] = back + 0.2

            x += long

        y += high

    return out


def cavern(wide=112, tall=42, flame=(70, 27), reach=22, rough=None):
    """laid on the back wall alone: cool and deep where the candles do not reach, amber close round them; on a `rough`
    wall (its seed) the light ends on the stones and not on a ring"""
    rows, columns = np.indices((tall, wide)).astype(float)
    away = np.hypot((columns - flame[0]) / 1.25, rows - flame[1])
    away = away if rough is None else away * (1 + relief(wide, tall, rough))
    values = np.zeros((tall, wide, 4), float)

    dark = stepped((away - reach) / (reach * 1.5), 6) * 0.72
    warm = stepped(1 - away / (reach * 1.15), 6) * 0.62
    values[..., :3] = np.where((warm > 0)[..., None], AMBER * 0.86, COOL)
    values[..., 3] = 255 * np.maximum(dark, warm)

    return image(values)


def pool(wide=58, tall=8):
    """the light on the straw's own top rows"""
    rows, columns = np.indices((tall, wide)).astype(float)
    away = np.hypot((columns - wide / 2 + 0.5) / (wide / 2), rows / tall)
    cover = stepped(1.1 - away, 5) * 0.8

    return image(np.dstack([np.tile(POOL, (tall, wide, 1)), 255 * cover]))


def braziers():
    lines = BOWL.strip('\n').split('\n')
    # its legs a row longer, their feet on a stone's shade of their own
    lines = [*lines[:10], lines[9], *lines[10:]]
    values = np.zeros((len(lines), len(lines[0]), 4), np.uint8)
    for y, line in enumerate(lines):
        for x, mark in enumerate(line):
            if mark != '.':
                values[y, x] = (*CLAY[mark], 255)

    bowl = grounded(Image.fromarray(values, 'RGBA'), 'no', 'ra-brazier', thick=0, spread=1.3, shade=170)

    return same_size([with_flame(bowl, flame, bowl.width // 2, 3) for flame in painted_flames(18)])


def glow(wide, tall, power=1.7, levels=12):
    """light to be added: black adds nothing"""
    rows, columns = np.indices((tall, wide)).astype(float)
    away = np.hypot((columns - wide / 2 + 0.5) / (wide / 2), (rows - tall / 2 + 0.5) / (tall / 2))
    light = stepped(np.clip(1 - away, 0, 1) ** power + 0.5 / levels, levels) * (away < 1)

    return image(np.dstack([np.array([255, 166, 78]) * light[..., None], np.where(light > 0, 255, 0)]))


GLOWS = {'ra-glow': lambda: glow(92, 68), 'ra-glow-small': lambda: glow(40, 34), 'ra-glow-flame': lambda: glow(46, 40, 1.4)}


def build():
    return {
        **lit('ra-candles', *candles()), **{f'ra-brazier-{i}': frame for i, frame in enumerate(braziers())},
        'ra-cavern': cavern(), 'ra-pool': pool(), 'ra-nook': cavern(32, 38, (8, 10), 9),
        'ra-hollow-wide': cavern(68, 32, (32, 18), 13, rough=4),
    }
