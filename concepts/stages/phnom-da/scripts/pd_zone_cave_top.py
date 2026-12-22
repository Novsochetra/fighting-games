"""The top of the great chamber, drawn in one piece from the lake's roof up into the rock the hoist's ride
passes: the hole to the day, which goes on up as a leaning cleft, and the hoist's shaft beside it. It is
cut on the screen's first row: what is under it stands in the zone (`cave-chimney`, `cave-hoist-recess`),
what is over it is laid on the ride (`ride/cave-roof`), so nothing changes on that line."""
import numpy as np

from pd_art import BACKDROPS
from pd_hill_kit import picture_of, rgba
from pd_kit_matter import calmed, noise, paint, ramp
from pd_rides_lip import brow, brow_rows
from pd_zone_cave_cleft import cleft
from pd_zone_cave_rock import wall
from pd_zone_cave_roof import duskily, roof
from PIL import Image

# the canvas: its first column is the last screen's column -SHIFT, its row LINE the screen's first row
SHIFT, WIDTH = 8, 400
LINE, UNDER = 190, 138
SIZE = (WIDTH, LINE + UNDER)
WORLD = 6876
DEEP = ramp('#242838', '#30364a', '#3f475a', '#50596a', '#646d7b', '#7b858f', '#98a1a5')
# the hoist's shaft between the roof's rim and the right wall, and its rope, in screen columns
SHAFT = (188, 376)
ROPE = 268
POLES = (198, 326)
TIMBER = ramp('#231d19', '#3b3028', '#574839', '#77644c', '#9a8463')


def rows_up():
    """How far over the screen's first row each row lies, and every pixel's place."""
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]]

    return LINE - y, x - SHIFT


def recess():
    """The shaft behind the hoist, two steps cooler than the play rock: the day comes down it in a
    column round the rope, paling toward the deck, and it darkens under the rock either side."""
    up, x = rows_up()
    down = np.clip(-up / UNDER, 0, 1)
    solid = (x >= SHAFT[0]) & (x < SHAFT[1])
    beam = np.clip(1.25 - np.abs(x - ROPE - 2) / (19 + down * 9), 0, 1) ** 1.2
    wet = (noise(SIZE, (2, 34), 72) > 0.7) & (x % 3 > 0)
    side = np.clip(np.minimum(x - SHAFT[0], SHAFT[1] - x) / 34, 0, 1)
    tones = wall(SIZE, (17, 9), 73) * 0.72 + 0.1 + down * 0.9 + beam * (1.1 + down * 0.7) + (side - 1) * 1.3
    tones += np.where(wet, 0.7 * beam - 0.35, 0) - np.clip(up / 60, 0, 1) * 0.9

    return paint(np.where(solid, np.clip(calmed(tones), 0, 6), np.nan), DEEP).astype(float)


def lit_shaft(deep, up, x):
    """Over the line the shaft as the zone shows it under its shade and its light, both lost upward."""
    share = np.clip(1 - up / 64, 0, 1)[..., None]
    beam = np.clip(1.35 - np.abs(x - ROPE + 1) / 11, 0, 1)[..., None] * share * np.array([52, 58, 60])
    out = deep.copy()
    out[..., :3] = deep[..., :3] * np.minimum(duskily(np.maximum(up, 0), x, WORLD, 64, 1), 0.72) + beam

    return out


def poles(pixels):
    """The shaft's two guide poles come down through the line and end in a socketed timber each."""
    guide = np.asarray(Image.open(BACKDROPS / 'ride/hoist-guide.png').convert('RGBA')).astype(float)
    for left in POLES:
        first = left + SHIFT
        for up in range(9, 80):
            strip = guide[(-1 - up) % guide.shape[0]]
            there = strip[:, 3] > 0
            pixels[LINE - up, first:first + guide.shape[1]][there] = strip[there]
        bracket(pixels, first - 7, LINE - 12)

    return pixels


def bracket(pixels, left, top):
    """A beam's end let into the wall, the pole's foot in it, lashed on both sides."""
    rows = [2.6, 3.4, 3.0, 2.6, 2.2, 1.8, 1.0, 0.0]
    for row, tone in enumerate(rows):
        for column in range(26):
            grain = 0.5 * ((column * 5 + row * 3) % 11 < 3)
            pixels[top + row, left + column] = (*TIMBER[int(np.clip(round(tone - grain), 0, 4))], 255)
    for column in (4, 5, 6, 19, 20, 21):
        for row in range(-1, 8):
            pixels[top + row, left + column] = (*TIMBER[4 - (row % 2) - (column % 3 == 0)], 255)


def scene():
    """Everything over and under the line, back to front."""
    up, x = rows_up()
    rock, deep = roof(up, x, WORLD), recess()
    inside = (up > 0) & (x >= SHAFT[0] + 14) & (x < SHAFT[1] - 42)
    out = rock.copy()
    out[inside] = lit_shaft(deep, up, x)[inside]
    out = brow(out, inside, brow_rows(WIDTH, LINE, 62, 171), 173)
    out = poles(out)

    return out, deep


def cut(picture, rows, columns=(0, WIDTH)):
    return picture_of(picture[rows[0]:rows[1], columns[0]:columns[1]])


def join():
    out, _ = scene()
    over, _ = cleft(SIZE, LINE, SHIFT)
    over = over[:LINE].copy()
    up, x = rows_up()
    over[..., :3] *= duskily(up[:LINE], x[:LINE], WORLD, 64, 1)
    there = over[..., 3] > 0
    out = out[:LINE]
    out[there] = over[there]

    return picture_of(out)


def shaft_recess():
    """The shaft's foot in the zone: from the screen's first row to under the deck."""
    _, deep = scene()

    return jambed(rgba(cut(deep, (LINE, LINE + UNDER), (SHAFT[0] + SHIFT, SHAFT[1] + SHIFT))))


def jambed(pixels):
    """The shaft's left end, where it stands before the far wall: broken rock, its edge lit by the day that
    falls beside it, a crease of shade behind it."""
    rows = np.arange(pixels.shape[0])
    out = np.round(3.4 + noise((160, 8), (11, 8), 421)[0][: len(rows)] * 3.2 + noise((160, 8), (4, 8), 422)[0][: len(rows)] * 1.5).astype(int)
    lit = noise((80, 8), (5, 8), 423)[0]
    for row in rows:
        edge = int(np.clip(out[row], 0, 7))
        pixels[row, :edge] = 0
        worn = lit[row // 2] > -0.2
        for deep, tone in enumerate((4, 3, 2, 1, 0, 1) if worn else (2, 2, 1, 0, 1, 1)):
            pixels[row, edge + deep, :3] = DEEP[tone]

    return picture_of(pixels)


def chimney():
    """The hole to the day under the line, with the rock the roof's square ends are hidden by."""
    pixels, columns = cleft(SIZE, LINE, SHIFT)

    return cut(pixels, (LINE, LINE + 92), columns)
