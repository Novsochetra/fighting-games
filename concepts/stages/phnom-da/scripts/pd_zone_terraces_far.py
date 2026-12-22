"""What lies far below the Brick Terraces: the plate of the torn cloud, the same sky once the slate deck has
come over it from the top, and the flooded plain with its dikes of palms, seen from up here, under its mist."""
import numpy as np
from PIL import Image

from pd_art import graded, painting
from pd_hill_kit import HEIGHT, canvas, fewer_colours, picture_of, rgba
from pd_kit_matter import noise

SLATE = np.array((122, 134, 139), float)
# how much lighter than its painting: the rain is over, and the day behind the cloud silvers it
SILVERED = 12
MIST = [(196, 206, 196), (208, 215, 202), (219, 224, 208)]


def torn_sky():
    return graded(painting('sky-break', 504, 56, keyed=False), (1.02, 0.99, 1.0), 0.9, SILVERED)


def sky():
    """The plate, 0.03: the cloud tears and the first gold shows low on the left."""
    return torn_sky().convert('RGB')


# the cloud over the painting's second tear, along the lit edge of its underside; moved over the first one
DECK = ((228, 13), (240, 17), (252, 27), (268, 32), (281, 40), (296, 46), (310, 52), (326, 55), (340, 64), (356, 68), (368, 76),
        (384, 80), (420, 86), (504, 92))
OVER = (118, 4)


def billows(width, first=352):
    """Past the painted edge the cloud's foot goes on in round lobes, no two as wide or as deep."""
    out, x, random = np.zeros(width), first, np.random.default_rng(6)
    while x < width:
        wide = int(random.integers(9, 26))
        part = np.linspace(-1, 1, wide)
        out[x:x + wide] = (part ** 2 * wide * 0.28)[:width - x]
        x += wide

    return out


def deck_over(plate):
    """The deck moved over the first tear, and past its own end turned over, so that it runs on to the side."""
    mask = np.array(Image.new('L', plate.size))
    foot = np.interp(np.arange(plate.width), *zip(*DECK)) - billows(plate.width)
    # it starts as raggedly as it ends
    start = DECK[0][0] + noise((32, HEIGHT), (6, 5), 9)[:, :1] * 12 + np.maximum(13 - np.arange(HEIGHT)[:, None], 0) * 1.4
    mask[(np.arange(HEIGHT)[:, None] < foot) & (np.arange(plate.width) >= start)] = 255
    mask = Image.fromarray(mask)
    deck = plate.copy()
    deck.putalpha(mask)
    across, down = OVER
    moved = canvas(plate.width)
    moved.alpha_composite(deck.crop((across, 0, plate.width, HEIGHT - down)), (0, down))
    end = plate.width - across
    moved.alpha_composite(moved.crop((end - across, 0, end, HEIGHT)).transpose(Image.Transpose.FLIP_LEFT_RIGHT), (end, 0))
    for row in range(down):
        moved.paste(moved.crop((0, down, plate.width, down + 1)), (0, row))
    plate.alpha_composite(moved)

    return plate


# the heavy folds of the storm's painting, brought to where the deck is one flat grey: [from x, to x, how wide, down to row]
FOLDS = (236, 232, 272, 62)


def folded(plate):
    """The deck's belly in the storm's own folds: their lights and darks about the deck's grey, lost toward its foot."""
    pixels = rgba(plate)
    left, to, wide, foot = FOLDS
    piece = rgba(painting('sky-rain', 528, 40, keyed=False))[:foot, left:left + wide, :3]
    light = piece @ np.array([0.3, 0.59, 0.11])
    rows, columns = np.mgrid[0:foot, 0:wide]
    lost = np.clip((foot - rows) / 16, 0, 1) * np.clip((columns - rows * 0.7) / 30, 0, 1)
    pixels[:foot, to:to + wide, :3] += ((light - np.median(light)) * lost * 0.95)[..., None] * (0.94, 1, 1.05)

    return picture_of(pixels.clip(0, 255))


def slate_sky():
    """The same sky as he nears the last wall: the deck has slid over the blue from the top, slate over all of it,
    and what light is left lies low and warm along the plain."""
    pixels = rgba(folded(deck_over(torn_sky())))
    rows = np.arange(HEIGHT)[:, None, None]
    high, low = np.clip((104 - rows) / 50, 0, 1), np.clip((rows - 74) / 40, 0, 1)
    pixels[..., :3] += (SLATE - pixels[..., :3]) * 0.4 * high
    pixels[..., :3] *= 1 + (np.array((1.03, 0.94, 0.8)) - 1) * low

    return fewer_colours(picture_of(pixels), 72)


# the painting's plain, 500 across: its shore is set down to row 146, and its mountains further, behind the palms
DOWN, MOUNTAINS_DOWN, PALMS_AT = 28, 18, 97
# where its hill with a hut on it stands: quieter lengths of the same shore go over it
HILL, INSTEAD = (36, 182), ((412, 500), (0, 36), (412, 434))
AIR = np.array((192, 203, 190), float)


def plain(width=500):
    """0.08. The way he came, seen from the hill: mountains, one sheet of water, dikes with their palms."""
    painted = rgba(painting('terrace-far', width))
    painted[80:149, slice(*HILL)] = np.concatenate([painted[80:149, slice(*part)] for part in INSTEAD], axis=1)
    pixels = painted.copy()
    pixels[:PALMS_AT] = 0
    ridge = painted[:PALMS_AT + 12 - MOUNTAINS_DOWN]
    behind = np.zeros_like(pixels)
    behind[MOUNTAINS_DOWN:MOUNTAINS_DOWN + ridge.shape[0]] = ridge
    clear = pixels[..., 3] == 0
    pixels[clear] = behind[clear]

    scene = np.zeros((HEIGHT, width, 4))
    scene[DOWN:] = pixels[:HEIGHT - DOWN]
    rows = np.arange(HEIGHT)[:, None]
    air = 0.68 - np.clip((rows - 110) / 90, 0, 1) * 0.3
    scene[..., :3] += (AIR - scene[..., :3]) * air[..., None]
    # what the painting's own dark specks left open under the palms
    scene[(scene[..., 3] == 0) & (rows > DOWN + PALMS_AT)] = (*AIR * 0.9, 255)
    misted(scene)

    return fewer_colours(picture_of(scene), 64)


# banks of mist, far to near: [row, how thick, how many strokes, how long]
BANKS = ((146, 2, 26, (14, 40)), (158, 3, 44, (18, 56)), (173, 5, 80, (22, 70)), (190, 8, 130, (26, 90)))


def misted(pixels, seed=11):
    """Mist that lies on the water in long level strokes, thicker toward the foot of the hill."""
    random = np.random.default_rng(seed)
    width = pixels.shape[1]
    for i, (line, thick, count, long) in enumerate(BANKS):
        places = noise((width, 16), (40, 8), seed + i)[0]
        for _ in range(count):
            x = int(random.integers(-20, width))
            run = int(random.integers(*long))
            row = line + int(round(random.normal(0, thick * 0.6) - places[min(max(x, 0), width - 1)] * thick))
            here = slice(max(x, 0), min(x + run, width))
            if 0 <= row < HEIGHT:
                pixels[row, here, :3] = MIST[int(random.integers(0, 3))]
                inner = slice(max(x + 4, 0), min(x + run - 5, width))
                pixels[min(row + 1, HEIGHT - 1), inner, :3] = MIST[int(random.integers(0, 2))]
