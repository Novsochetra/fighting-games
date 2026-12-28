"""The raiders' own craft: a raft of big bamboos with their crates under gold tarp (from astern, she
drifts off), and a plank skiff of red-brown timber (from ahead, she founders by the stern). Each has her
wreck and, for the skiff and the raft alike, four drawings of her going down stern first.
"""
import numpy as np

from bc_boat_tools import BAMBOO, Canvas, STONE, TARP, TIMBER, save_boat

# the sprite, its deck row `top` and its walked deck from `left` for `deck` columns
RAFT = {'width': 96, 'height': 34, 'left': 8, 'deck': 80, 'top': 16}
SKIFF = {'width': 96, 'height': 34, 'left': 14, 'deck': 68, 'top': 16}
DOWN_FRAMES = 4


def cane(canvas, x, y, long, seed):
    """One bamboo: lit above, dark below, a ring at each joint and its cut end pale."""
    for row, colour in enumerate([BAMBOO[4], BAMBOO[3], BAMBOO[2], BAMBOO[1]]):
        canvas.rect(x, y + row, long, 1, colour)
    for joint in range(x + 6 + seed % 7, x + long - 3, 15):
        canvas.rect(joint, y, 1, 4, BAMBOO[1])
        canvas.rect(joint + 1, y, 1, 3, BAMBOO[4])
    canvas.rect(x, y, 2, 4, BAMBOO[4])
    canvas.rect(x + long - 2, y, 2, 4, BAMBOO[3])
    canvas.rect(x + long - 1, y + 1, 1, 2, BAMBOO[0])


def lashing(canvas, x, y, high):
    canvas.rect(x, y, 2, high, TIMBER[1])
    canvas.rect(x + 2, y, 1, high, TIMBER[0])
    for row in range(y + 1, y + high, 3):
        canvas.rect(x, row, 2, 1, TARP[2])


def cargo(canvas, x, foot):
    """A crate of cut stone under a tarp tied down, no taller than a man's knee."""
    canvas.rect(x, foot - 9, 15, 9, TIMBER[2])
    for plank in (0, 5, 10):
        canvas.rect(x + plank, foot - 9, 1, 9, TIMBER[0])
    canvas.rect(x, foot - 9, 15, 1, TIMBER[4])
    canvas.rows(x - 1, foot - 13, ['...llllllllll....', '.llmmmmmmmmmmll..', 'lmmmmnmmmmmmmmml.',
                                   'mmnnnnnnnnnnnnnmm', 'n..n.......n...n.'],
                {'l': TARP[3], 'm': TARP[2], 'n': TARP[1]})


def raft_body():
    canvas = Canvas(RAFT['width'], RAFT['height'])
    top = RAFT['top']
    cargo(canvas, 12, top)
    canvas.line((66, top - 1), (84, top - 9), TIMBER[3], 2)
    canvas.rows(82, top - 13, ['.cc', 'ccc', 'cc.', 'c..'], {'c': TIMBER[4]})
    for layer, (x, long) in enumerate([(3, 88), (6, 86), (1, 90), (8, 80)]):
        cane(canvas, x, top + layer * 4, long, layer * 3)
    for x in (16, 47, 76):
        lashing(canvas, x, top - 1, 15)
    canvas.outline(STONE[0])

    return canvas.image()


def strake(canvas, row, left, right, shade):
    canvas.rect(left, row, right - left, 3, TIMBER[shade])
    canvas.rect(left, row, right - left, 1, TIMBER[min(4, shade + 2)])
    canvas.rect(left, row + 3, right - left, 1, TIMBER[0])
    for nail in range(left + 5, right - 3, 11):
        canvas.dot(nail, row + 2, TARP[2])


def skiff_body():
    canvas = Canvas(SKIFF['width'], SKIFF['height'])
    top, left, deck = SKIFF['top'], SKIFF['left'], SKIFF['deck']
    cargo(canvas, left + 4, top)
    canvas.rows(left + 24, top - 6, ['..rr..', '.r..r.', 'rsrsrs', 'srsrsr', '.ssss.', '..ss..'],
                {'r': TARP[2], 's': TARP[1]})
    for index, (inset, shade) in enumerate([(0, 2), (3, 2), (7, 1), (13, 1)]):
        strake(canvas, top + index * 4, left - 8 + inset, left + deck + 12 - inset, shade)
    post(canvas, left - 8, top, -1)
    post(canvas, left + deck + 8, top, 1)
    canvas.outline(STONE[0])

    return canvas.image()


def post(canvas, x, top, side):
    """The raised stem and stern, curling a little outward."""
    for step in range(11):
        lean = side * (step * step // 22)
        canvas.rect(x + lean, top - step, 4, 2, TIMBER[2])
        canvas.rect(x + lean + (0 if side < 0 else 3), top - step, 1, 2, TIMBER[4])
    canvas.rect(x + side * 5, top - 11, 4, 2, TIMBER[3])


def wrecked(picture, top, seed):
    """Broken: planks gone in two ragged gaps, the ends sprung up and down by whole pixels."""
    pixels = np.asarray(picture).copy()
    height, width = pixels.shape[:2]
    random = np.random.default_rng(seed)
    for middle in (int(width * 0.34), int(width * 0.66)):
        for row in range(top - 2, height):
            gap = int(random.integers(1, 5)) + max(0, 4 - abs(row - top))
            pixels[row, max(0, middle - gap):middle + gap] = 0
    out = np.zeros_like(pixels)
    for column in range(width):
        sprung = 2 if int(width * 0.34) < column < int(width * 0.66) else (column // 23) % 2
        out[sprung:, column] = pixels[:height - sprung, column]
    out[:top - 6, int(width * 0.34):int(width * 0.7)] = 0

    return Canvas_from(out)


def Canvas_from(pixels):
    canvas = Canvas(pixels.shape[1], pixels.shape[0])
    canvas.pixels = pixels

    return canvas.image()


def going_down(picture, frame):
    """Stern first: every column sinks by whole pixels, the more the nearer the stern."""
    pixels = np.asarray(picture)
    height, width = pixels.shape[:2]
    out = np.zeros((height + 16, width, 4), np.uint8)
    for column in range(width):
        drop = round((1 - column / width) * 4 * (frame + 1))
        out[drop:drop + height, column] = pixels[:, column]

    return Canvas_from(out)


def down_strip(picture):
    frames = [going_down(picture, i) for i in range(DOWN_FRAMES)]
    canvas = Canvas(frames[0].width * DOWN_FRAMES, frames[0].height)
    for index, frame in enumerate(frames):
        canvas.paste(frame, index * frame.width, 0)

    return canvas.image()


def paint_raider_boats():
    painted = []
    for name, body, seed in [('raft', raft_body(), 5), ('skiff', skiff_body(), 9)]:
        painted.append(save_boat(body, f'bc-{name}.png'))
        painted.append(save_boat(wrecked(body, RAFT['top'], seed), f'bc-{name}-wreck.png'))
        painted.append(save_boat(down_strip(body), f'bc-{name}-down.png'))

    return painted
