"""The market on the first decks: the seller's bench with what the raiders have not eaten yet, the fish on
their pole. The stall over it is `pd_zone_village_stall.py`."""
import numpy as np

from pd_art import painting
from pd_zone_village_matter import CANE, INK, blank, box, cane, glow_on, inked, lay, letters

CLOTH_RED = [(66, 24, 28), (112, 36, 34), (156, 50, 42), (190, 76, 56), (214, 112, 82)]
CLOTH_PALE = [(74, 62, 56), (128, 112, 92), (172, 156, 126), (208, 194, 160), (232, 222, 192)]


GREENS = [(28, 52, 40), (52, 88, 48), (92, 128, 56), (146, 172, 82)]
FRUIT = {
    'mango': [(120, 70, 34), (196, 130, 46), (232, 176, 70), (248, 216, 124)],
    'chilli': [(84, 22, 26), (150, 38, 34), (200, 62, 44), (232, 120, 78)],
    'lime': [(40, 66, 40), (84, 118, 48), (134, 160, 64), (186, 202, 110)],
}
WEAVE = [(62, 46, 36), (112, 84, 54), (158, 124, 78), (196, 164, 108)]


def basket(rng, width, height, fruit):
    """A round basket seen from the side, heaped with one thing."""
    canvas = blank(width, height + 6)
    ramp = FRUIT.get(fruit, GREENS)
    for x in range(1, width - 1):
        heap = round(5 * np.sin(np.pi * (x + 0.5) / width) + rng.uniform(-0.8, 0.8))
        for y in range(6 - heap, 7):
            canvas[y, x] = (*ramp[int(rng.integers(0, 3)) if fruit != 'mango' else 1], 255)
    if fruit in ('mango', 'lime'):
        for x in range(2, width - 4, 4):
            for y in (2 + (x // 4) % 2, 4):
                lay(canvas, letters(['.ll.', 'lmmd', '.dd.'], {'l': ramp[3], 'm': ramp[2], 'd': ramp[1]}), x, y)
    for row in range(height):
        bite = 0 if row < 2 else 1 + (row > height * 0.6)
        for x in range(bite, width - bite):
            level = 3 - round(2.4 * x / width) - ((x + row) % 3 == 0) - (row == height - 1) + (row < 2)
            canvas[6 + row, x] = (*WEAVE[max(0, min(3, level))], 255)

    return inked(np.pad(canvas, ((1, 0), (1, 1), (0, 0))), 'lrt')


FISH = ['.....kk....k.', '..kkkmmkkkkmk', '.kllmmmmmmmdk', 'keellmmmmmddk', '.kllmmmmmmmdk', '..kkkddkkkkdk', '.....kk....k.']
SILVER = {'k': (32, 40, 48), 'e': (240, 236, 214), 'l': (206, 214, 206), 'm': (150, 166, 168), 'd': (96, 114, 122)}


OIL_LAMP = ['..h..', '.hwh.', '.hwh.', '..m..', 'kkkkk', 'kdddk', '.kdk.']
OIL_INKS = {'k': INK, 'd': (126, 70, 46), 'm': (246, 148, 54), 'h': (255, 204, 104), 'w': (255, 242, 196)}


# a little tin lantern, its flame at (22, 17) of the bench's picture
TIN_LAMP = ['..kkk..', '.kdddk.', 'kkkkkkk', '.khwhk.', '.kwwwk.', '.khwhk.', '.kmhmk.', 'kkkkkkk']


def back_mat():
    """The matting that shuts the stall's back where nothing is heaped before it, in the cloth's shade."""
    canvas = blank(80, 20)
    for y in range(20):
        for x in range(55, 73):
            strip = (x // 2 + y // 2) % 2
            canvas[y, x] = (*WEAVE[1 if strip and y > 5 else 0], 255)

    return canvas


def goods():
    """The seller's bench: mangoes, morning glory, chillies in their baskets, two fish on a leaf and
    the clay oil lamp among them, its flame at (59, 12), its light on all of it; over the mangoes the
    stall's own small lantern on its cord, tucked in under the awning out of the rain."""
    rng = np.random.default_rng(12)
    canvas = np.concatenate([back_mat(), blank(80, 13)])
    for left, wide, tall, what in ((3, 19, 9, 'mango'), (22, 17, 8, 'greens'), (39, 15, 8, 'chilli')):
        piece = basket(rng, wide, tall, what)
        lay(canvas, piece, left, 18 - piece.shape[0])
    box(canvas, 64, 15, 78, 17, GREENS[1])
    box(canvas, 63, 17, 79, 18, GREENS[0])
    lay(canvas, letters(FISH, SILVER), 65, 9)
    glow_on(canvas, (59, 13), 30, 0.5)
    glow_on(canvas, (22, 6), 30, 0.55)
    lay(canvas, letters(OIL_LAMP, OIL_INKS), 57, 11)
    cane(canvas, 0, 18, 80, 22, 4, 13)
    box(canvas, 0, 22, 80, 23, INK)
    for left in (5, 37, 70):
        cane(canvas, left, 23, left + 4, 31, 4, 9)
        box(canvas, left - 1, 23, left, 31, INK)
        box(canvas, left + 4, 23, left + 5, 31, INK)
    canvas[31, 3:78] = (12, 16, 20, 150)
    canvas[32, 6:75] = (12, 16, 20, 90)
    hung = np.concatenate([blank(80, 10), canvas])
    box(hung, 22, 0, 23, 12, CANE[2])
    box(hung, 55, 5, 73, 10, WEAVE[0])

    return lay(hung, letters(TIN_LAMP, OIL_INKS), 19, 12)


def fish_rack():
    """Fish drying on one pole between two posts, from the painting, its lower row taken off."""
    raw = np.asarray(painting('village-near', 270)).copy()[50:97, 5:57]
    first, legs = raw[:24].copy(), raw[29:].copy()
    legs[:, 10:41] = 0

    return np.concatenate([first, legs])


def line(canvas, start, end, colours, thick=1):
    (x0, y0), (x1, y1) = start, end
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps):
        x = round(x0 + (x1 - x0) * i / max(1, steps - 1))
        y = round(y0 + (y1 - y0) * i / max(1, steps - 1))
        for down in range(thick):
            if 0 <= y + down < canvas.shape[0] and 0 <= x < canvas.shape[1]:
                canvas[y + down, x] = (*colours[min(down, len(colours) - 1)], 255)
