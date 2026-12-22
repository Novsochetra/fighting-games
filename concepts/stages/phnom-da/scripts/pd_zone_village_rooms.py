"""The rooms of the village's houses as they are seen through their openings. The long house's are where
the second wave is fought, so its walls stay two steps under a raider's skin: only the mouth of the
hearth and the lamp's own pane are bright."""
import numpy as np

from pd_zone_village_matter import CANE, FIRE, STRAW, blank, box, lay, letters, strands, tone

DARK = {'k': (30, 18, 24), 'd': (58, 30, 28), 'r': (110, 50, 32), 'l': (222, 132, 60)}
KETTLE = ['...kk...', '..k..k..', '..k..k..', '.kkkkkk.', 'kddddddk', 'kdrdddlk', '.kddddk.', '..kkkk..']
GOURD = ['..k..', '..k..', '.kdk.', '.kdk.', 'kdddk', 'kddlk', 'kdddk', '.kkk.']


def lit_room(rng, width, height, fire):
    """The inside of a room seen through an opening: boards lit from the hearth at `fire`, darker by
    whole steps toward the corners."""
    ys, xs = np.mgrid[:height, :width]
    away = np.hypot(xs - fire[0], (ys - fire[1]) * 1.1)
    level = 5 - away / (width * 0.17)
    level += np.repeat(strands(rng, width, 0.35)[None], height, 0)
    level[:, ::7] -= 0.8
    out = blank(width, height)
    out[...] = np.dstack([tone([(44, 24, 28), (70, 34, 30), *FIRE[:5]], level), np.full(level.shape, 255, np.uint8)])

    return out


# the back wall by lamplight, from the dark under the eave to the clay round the fire's mouth
UMBER = [(36, 26, 32), (50, 36, 38), (64, 46, 42), (80, 57, 47), (100, 71, 53), (132, 88, 54), (188, 116, 58),
         (238, 170, 82)]


def dim_room(rng, width, height, fire, reach):
    """Split bamboo behind the fighters: `reach` columns from the `fire` it is as dark as it gets."""
    ys, xs = np.mgrid[:height, :width]
    away = np.hypot(xs - fire[0], (ys - fire[1]) * 1.05)
    level = np.interp(away, [0, 5, 8, 12, reach * 0.6, reach], [7.4, 6.6, 5.4, 4.4, 3.2, 1.6])
    level += np.repeat(strands(rng, width, 0.3)[None], height, 0)
    level[:, ::5] -= 0.9
    level[ys < 5] -= 1.4
    level[(ys % 12 == 9) & (away > 9)] -= 0.7
    out = blank(width, height)
    out[...] = np.dstack([tone(UMBER, level), np.full(level.shape, 255, np.uint8)])

    return out


# glazed jars against the wall: ink, shade, body, the light down their near side, the pale rim
GLAZE = {'k': (24, 18, 26), 'd': (46, 34, 38), 'm': (78, 56, 48), 'g': (118, 86, 62), 'r': (198, 168, 122)}
TALL_JAR = ['..kkkk..', '.krrrrk.', '..kddk..', '.kdmmdk.', 'kddmmggk', 'kddmmggk', 'kddmmggk', 'kddmmmgk', '.kddmmk.',
            '.kddmmk.', '..kkkk..']
SHORT_JAR = ['.kkkkkkk.', 'krrrrrrrk', '.kddmmgk.', 'kdddmmggk', 'kdddmmggk', '.kddmmmk.', '..kkkkk..']
KNOB = ['kk', 'rk']


def shelf(room, left, right, row):
    box(room, left, row, right, row + 1, (154, 118, 78))
    box(room, left, row + 1, right, row + 2, (86, 62, 50))
    box(room, left, row + 2, right, row + 3, GLAZE['k'])


def rice_basket(width=14, height=10):
    """A flat-footed basket, its weave in two tones, its rim a hoop of cane."""
    out = blank(width, height)
    for y in range(height):
        inset = (y > 4) + (y > 7)
        for x in range(inset, width - inset):
            level = 2 + (x > width * 0.45) + ((x // 2 + y) % 2 == 0)
            out[y, x] = (*STRAW[level], 255)
        out[y, inset] = out[y, width - 1 - inset] = (*GLAZE['k'], 255)
    box(out, 0, 0, width, 1, GLAZE['k'])
    box(out, 1, 1, width - 1, 2, STRAW[6])
    box(out, 1, 2, width - 1, 3, STRAW[1])
    box(out, 2, height - 1, width - 2, height, GLAZE['k'])

    return out


def doorway(rng):
    """The long house's door, its reed blind rolled up under the lintel: a shelf with two lidded jars, one
    tall and one squat, and the rice basket on the floor under it."""
    way = dim_room(rng, 19, 34, (30, 22), 40)
    box(way, 0, 0, 19, 2, DARK['k'])
    shelf(way, 0, 19, 19)
    lay(way, letters(TALL_JAR, GLAZE), 1, 8)
    lay(way, letters(SHORT_JAR, GLAZE), 9, 12)
    lay(way, letters(KNOB, GLAZE), 13, 10)
    lay(way, rice_basket(), 2, 22)
    box(way, 0, 32, 19, 33, GLAZE['k'])
    box(way, 0, 33, 19, 34, UMBER[4])
    for row, level in enumerate((3, 2, 2, 1)):
        box(way, 0, 2 + row, 19, 3 + row, CANE[level])
    for x in (4, 14):
        box(way, x, 6, x + 1, 8, CANE[1])

    return way


def hearth_room(rng):
    """The long house's open front: the raiders' supper on the village's hearth, a clay mouth sixteen wide
    against a dark wall of split bamboo, with one jar on the shelf and a sack beside it."""
    room = dim_room(rng, 45, 32, (15, 25), 24)
    shelf(room, 27, 45, 14)
    lay(room, letters(TALL_JAR, GLAZE), 29, 3)
    lay(room, letters(GOURD, DARK), 38, 16)
    box(room, 21, 4, 22, 15, DARK['k'])
    lay(room, letters(KETTLE, DARK), 18, 14)
    box(room, 7, 28, 25, 32, DARK['k'])
    box(room, 8, 28, 24, 29, (132, 74, 44))
    box(room, 9, 30, 23, 31, DARK['d'])
    lay(room, rice_basket(13, 9), 29, 23)

    return room


def window(rng, width, height):
    """A pane with the room's lamp somewhere behind it."""
    pane = dim_room(rng, width, height, (width * 0.6, height * 0.55), 17)
    box(pane, 0, 0, width, 1, DARK['k'])
    for x in (width // 3, 2 * width // 3):
        box(pane, x, 0, x + 1, height, DARK['d'])

    return pane
