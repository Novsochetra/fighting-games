"""The yard's lift net: a boom off its post, two bent canes, the wet bag and what the storm has put in it."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_zone_village_market import line
from pd_zone_village_matter import CANE, INK, blank, box, cane, lashing, lay, letters


CORD = [(96, 88, 70), (150, 138, 108), (196, 186, 150), (232, 238, 228)]
LANTERN = 'dress/lantern-0.png'


def bag(canvas, tip, spread, sag):
    """The net's bag hung from the cane tips: a diamond mesh of wet cord, lit on its upper left, its
    rim and hem a cord thicker."""
    left, right, foot = tip[0] - spread[0] + 4, tip[0] + spread[0] - 4, tip[1] + spread[1]
    for x in range(left, right + 1):
        share = (x - left) / (right - left)
        hem = foot + round(sag * np.sin(np.pi * share))
        roof = tip[1] + round(spread[1] * abs(2 * share - 1) ** 1.7)
        for y in range(max(roof, foot - 1), hem + 1):
            if (x + y) % 5 == 0 or (x - y) % 5 == 0:
                canvas[y, x] = (*CORD[2 if (x - y) % 5 == 0 and share < 0.6 else 1], 255)
        canvas[hem, x] = (*CORD[1], 255)
        canvas[min(hem + 1, canvas.shape[0] - 1), x] = (*CORD[0], 255)
        canvas[foot - 1, x] = (*CORD[2], 255)


FISH = ['kk....kkkkk...', 'ktk.kkbbbbbkk.', '.ktkbbwwwsssek', '..ktsswwssssck', '.ktkccssscccs.', 'ktk.kkccccckk.',
        'kk....kkkkk...']
FISH_INKS = {'k': (26, 36, 48), 'b': (78, 108, 124), 's': (168, 190, 196), 'c': (206, 218, 214), 'w': (246, 250, 244),
             'e': (20, 22, 30), 't': (104, 130, 142)}
DULL = {**FISH_INKS, 's': (138, 162, 172), 'c': (170, 188, 190), 'w': (168, 190, 196)}
# [left, top] in the net's picture, and whether it lies the other way; the lowest are laid first
CATCH = ((60, 55, True), (86, 55, False), (74, 55, True), (81, 60, True), (66, 61, False))


def catch(canvas, tip, spread, dip):
    """Five fish in the bag's belly, kept in by its hem, two of them turning their silver at a time."""
    heap = blank(canvas.shape[1], canvas.shape[0])
    for i, (left, top, turned) in enumerate(CATCH):
        fish = letters(FISH, FISH_INKS if (i + dip) % 3 == 0 else DULL)
        lay(heap, fish[:, ::-1] if turned else fish, left, top + dip)
    for x in range(heap.shape[1]):
        share = (x - tip[0] + spread[0] - 4) / (2 * spread[0] - 8)
        heap[tip[1] + spread[1] - 1 + round(20 * np.sin(np.pi * np.clip(share, 0, 1))):, x] = 0
    lay(canvas, heap, 0, 0)
    # the mesh that holds them, one cord in two
    rows, columns = np.nonzero(heap[..., 3])
    cords = (columns - rows) % 10 == 0
    canvas[rows[cords], columns[cords]] = (*CORD[1], 255)


def canes(canvas, tip, spread):
    """The two bent canes seen from the side, from the boom's tip down to the bag's corners."""
    for side in (-1, 1):
        for i in range(48):
            share = i / 47
            x = tip[0] + side * round((spread[0] - 4) * share)
            y = tip[1] + round(spread[1] * share ** 1.9)
            canvas[y, x] = (*CANE[4 if side < 0 else 3], 255)
            canvas[min(y + 1, canvas.shape[0] - 1), x] = (*CANE[1], 255)


def lift_net(dip=0):
    """A village lift net: a boom from its post up to two bent canes and the net's bag hanging from
    them over the water, `dip` rows lower as it sways; the yard's lantern hangs on its bracket on the
    post's other side, its flame at (14, 75)."""
    canvas = blank(120, 104)
    tip = (80, 12 + dip)
    spread = (36, 36)
    bag(canvas, tip, spread, 20)
    catch(canvas, tip, spread, dip)
    canes(canvas, tip, spread)
    # the wet on the two canes, running down them
    for share in (0.22 + dip * 0.1, 0.62 + dip * 0.09):
        for side in (-1, 1):
            x, y = tip[0] + side * round((spread[0] - 4) * share), tip[1] + round(spread[1] * share ** 1.9)
            canvas[y, x:x + 2] = (*CORD[3], 255)
    line(canvas, (27, 78), tip, (CANE[4], CANE[3], CANE[1], INK), 4)
    line(canvas, (27, 44), (tip[0] - 1, tip[1]), (CORD[1],))
    cane(canvas, 23, 40, 27, 104, 4, 14)
    box(canvas, 22, 40, 23, 104, INK)
    box(canvas, 27, 40, 28, 104, INK)
    lashing(canvas, 23, 75, 5, 5)
    lashing(canvas, tip[0] - 2, tip[1] - 1, 5, 4)
    for row, colour in enumerate((INK, CANE[4], CANE[2], INK)):
        box(canvas, 9, 48 + row, 23, 49 + row, colour)
    for i in range(6):
        canvas[52 + i, 17 + i] = (*CANE[2], 255)
    lay(canvas, np.asarray(Image.open(BACKDROPS / LANTERN).convert('RGBA')), 6, 52)

    return canvas
