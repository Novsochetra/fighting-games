"""The back wall between the two pillars of each low hall, whole as ChatGPT painted it in the second scene: the dark under the
roof, the big worn stones round the window, and those the oil lamp lights. Columns and rows are those of the painting, places
those of the screen. `pk_hall_painted_halls.py` lays them."""
import numpy as np

from pk_sheet import onto, palette_of
from pk_wall_painted_cut import LUMA, cut, lay_on
from pk_wall_painted_grade import tone
from pk_wall_painted_tones import calmed

SCENE = 'gal-scene-2'
# the wall with the window: left of three columns that go, and right of them. Our own window stands before that place
WEST, WEST_AT = ((109, 118, 135, 190), (138, 118, 163, 190)), (120, 120)
# the three courses the lamp hangs on and lights, no column of them left out: its light runs over their joints. Under them are
# stones of the plain wall
EAST, EAST_AT = (315, 134, 350, 171), (320, 127)
# the flame, which moves and is a picture of its own: its rows and columns, and how much green it has
FLAME, GREEN = (147, 160, 329, 338), 145
# how it moves, picture after picture: so many rows lower, and its first rows so many columns to the side
BENT = ((0, 0), (0, 1), (2, -1))
TIP = 5
# a stone with nearly as much blue as green is wine-red, too red for a hall in the dusk: how much of its red is green, and blue,
# once it is brown, and between which shares of blue to green it turns
BROWN, WINE = (0.56, 0.38), (0.6, 0.85)
# how much of the painted red, green and blue there is, as the other stones here are browner, and what a stone has at the most: a
# hall is dimmer than all that lies in the open
WEST_LIGHT, EAST_LIGHT, MOST = (0.86, 0.98, 1.0), (0.84, 0.85, 0.92), 166

# a bay has so many colours, and a pixel with fewer neighbours of its own is speckle, as these faces are painted finer than the
# others. A joint is as thin as speckle, so no pixel takes a colour more steps lighter or darker than this; and the gold on the
# lamp, from that colour on, stays as it is
COLOURS, LONELY, STEPS, GOLD = 22, 3, 2, 17
# past the painted courses the lamp's light goes on over what is round them: its middle on the screen, and how much more red,
# green and blue there is up to so far from it. It is round, and thins out in flat steps
LAMP_AT = (338, 150)
REACHES = ((23, (1.1, 1.06, 1.0)), (20, (1.2, 1.12, 1.0)), (17, (1.34, 1.2, 1.0)))
# our roof hangs lower than the painted one: rows from there down that are in its shade, and how much light is left there
UNDER_THE_ROOF = ((140, 0.5), (142, 0.7), (144, 0.88))
# the two pillars stand nearer to it than in the painting: how much of its light is left beside them, from so far from it on
THINS = ((8.5, 0.95), (12, 0.92), (14, 0.86), (16, 0.78), (18, 0.7))
# a stone it hardly reaches is as brown as the others: up to so much red it is, and none of what has more than the second
UNLIT = (96, 150)


def browned(piece, unlit=None):
    out = piece.copy()
    red, green, blue = (piece[..., channel] for channel in range(3))
    wine = np.clip((blue / np.maximum(green, 1) - WINE[0]) / (WINE[1] - WINE[0]), 0, 1)
    if unlit:
        wine = np.maximum(wine, np.clip((unlit[1] - red) / (unlit[1] - unlit[0]), 0, 1))
    for channel, share in enumerate(BROWN, 1):
        out[..., channel] += wine * np.maximum(share * red - out[..., channel], 0)

    return out


def is_flame(art, first=0, top=0):
    """The flame alone, in a cut that begins at this column and row."""
    rows, columns = np.mgrid[top:top + len(art), first:first + art.shape[1]]
    inside = (rows >= FLAME[0]) & (rows < FLAME[1]) & (columns >= FLAME[2]) & (columns < FLAME[3])

    return inside & (art[..., 1] > GREEN)


def without_the_flame(piece, first, top):
    """Where it burned is the light beside it: the nearest pixel of its row that is wall."""
    out, flame = piece.copy(), is_flame(piece, first, top)
    for row, column in np.argwhere(flame):
        free = np.flatnonzero(~flame[row])
        out[row, column] = piece[row, free[np.abs(free - column).argmin()]]

    return out


def quiet(piece):
    """Smooth faces: single pixels between two tones take the one round them."""
    colours = palette_of([piece], COLOURS)
    colours = colours[np.argsort(colours @ LUMA)]
    numbers = (onto(piece, colours)[..., None, :3] == colours).all(-1).argmax(-1)
    even = calmed(numbers, least=LONELY)
    even = np.where((np.abs(even - numbers) > STEPS) | (numbers >= GOLD), numbers, even)

    return np.dstack([colours[even], piece[..., 3]])


def shaded(piece, top):
    """What is right under the roof, in flat steps."""
    out = piece.copy()
    for row, light in reversed(UNDER_THE_ROOF):
        out[:max(row - top, 0), :, :3] = piece[:max(row - top, 0), :, :3] * light

    return out


def west_bay(on):
    """The wall round the window."""
    piece = np.concatenate([cut(SCENE, box) for box in WEST], 1)

    return lay_on(on, quiet(tone(browned(piece), WEST_LIGHT)), *WEST_AT)


def east_bay(on):
    """The wall round the lamp, without the lamp's flame."""
    first, top = EAST[:2]
    piece = tone(browned(without_the_flame(cut(SCENE, EAST), first, top), UNLIT), EAST_LIGHT, most=MOST)

    return lay_on(on, shaded(quiet(thinned(piece, *EAST_AT)), EAST_AT[1]), *EAST_AT)


def from_the_lamp(size, first=0, top=0):
    """How far every pixel of a picture is from the flame, whose first column and row on the screen are these."""
    rows, columns = np.mgrid[top:top + size[0], first:first + size[1]]

    return np.hypot(columns - LAMP_AT[0], rows - LAMP_AT[1])


def thinned(piece, first, top):
    out, far = piece.copy(), from_the_lamp(piece.shape, first, top)
    for reach, light in THINS:
        out[far >= reach, :3] = piece[far >= reach, :3] * light

    return out


def lamplit(on, below=0):
    """What stands round the lamp has its light too, from this row on."""
    rows, far, out = np.arange(len(on))[:, None], from_the_lamp(on.shape), on.copy()
    for reach, light in REACHES:
        near = (far < reach) & (rows >= below)
        out[near, :3] = on[near, :3] * light

    return np.clip(out, 0, 255)


def flame(picture, size):
    """The lamp's flame as it is painted, bent to one side, and lower, bent to the other. What goes under the rim is not seen."""
    lower, aside = BENT[picture]
    top, below, first, past = FLAME
    art = cut(SCENE, (first, top, past, below))
    art[..., 3] = is_flame(art, first, top) * 255.0
    art[:TIP] = np.roll(art[:TIP], aside, 1)
    column, row = EAST_AT[0] + first - EAST[0], EAST_AT[1] + top - EAST[1]

    return lay_on(np.zeros(size), art[:len(art) - lower], column, row + lower)
