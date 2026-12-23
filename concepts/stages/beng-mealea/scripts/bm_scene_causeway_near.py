"""The near water of the Naga Causeway (`fx/moat-near-0..3`): it closes over the feet of the columns, the
bank and the stage, holds all that stands over it upside down, broken by the ripple, and carries the light. Its
first rows are open where nothing stands, so it goes on into the far water with no line."""
from functools import cache

import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_kit_matter import noise, ramp
from bm_pieces import WEIGHTS
from bm_scene_causeway_held import BEFORE, LINE as TOP, SUNK, WIDE, over, shore

FRAMES = 4
ROWS = 21

SKY = ramp('#8fc7c0', '#78b9b6', '#61a7a9', '#4d959b', '#3f858f', '#347480', '#2a636f')
LINE, FOAM, GLINT = np.array([251, 233, 164]), np.array([197, 222, 190]), np.array([255, 251, 224])
# how high over the water lies what each row of it holds: what is close is as tall as it stands, what is high up
# is drawn together, or no roof would ever be seen in so narrow a water
HELD = ((0, 6, 10, 14, 20), (0, 9, 46, 96, 158))


OPENED = noise((WIDE, 64), (26, 1.5), 45) + noise((WIDE, 64), (7, 1.5), 46) * 0.35
DASHES = noise((WIDE, 64), (11, 1.2), 44)


def pushed(row, frame):
    """How far a dash of this row lies from what it mirrors, a little further on every frame."""
    x = np.arange(WIDE)
    swing = np.sin(x / 19 + row * 1.3 + frame * np.pi / 2) + np.sin(x / 7.3 - row * 0.8 - frame * np.pi / 2) * 0.6

    return np.round(swing * (0.5 + row * 0.13)).astype(int)


@cache
def swell(seed):
    return noise((WIDE, 64), (17, 3), seed)


def tones(row, count, frame, seed):
    grain = swell(seed)[(row * 3 + frame * 2) % 64]

    return np.clip(row / ROWS * count + grain * 0.9, 0, count - 0.01)


def pick(place, colours, row, frame):
    step = np.floor(place)
    over = (place - step) > DASHES[(row * 2 + frame) % 64] * 0.3 + 0.7

    return colours[np.clip(step + over, 0, len(colours) - 1).astype(int)]


def held(row, frame):
    """The colours of what stands over this row of the water, bent by the ripple, and where there is any."""
    picture, edge = over(), shore()
    down = np.maximum(0, row + TOP - edge)
    source = np.clip(np.arange(WIDE) + pushed(row, frame), 0, WIDE - 1)
    high = np.interp(down, *HELD).astype(int)
    seen = picture[np.clip(edge[source] - 1 - high, 0, picture.shape[0] - 1), source]

    return seen[..., :3].astype(float), seen[..., 3] > 0


def wet(frame):
    """The whole water of one frame: the sky's tones, and in them, as light and dark as it stands and a little of
    its own colour, all that is over it."""
    out = np.zeros((ROWS, WIDE, 4), np.uint8)
    for row in range(ROWS):
        water = pick(tones(row, len(SKY), frame, 5), SKY, row, frame)
        colours, on = held(row, frame)
        # the ripple opens lines of sky in whatever it holds
        on &= OPENED[(row * 2 + frame * 3) % 64] < 0.6 - row * 0.014
        light = (colours @ WEIGHTS)[:, None] / 255
        dim = water * (0.52 + 0.78 * light) * 0.7 + colours * 0.3
        out[row, :, :3] = np.clip(np.where(on[:, None], dim, water), 0, 255)
        out[row, :, 3] = 255

    return Image.fromarray(out)


@cache
def inks_of():
    """One palette for all its frames, or its colours would flicker."""
    return np.concatenate([palette_of([wet(0)], 26), SKY])


def near_water(frame):
    out = np.asarray(onto(wet(frame), inks_of())).copy()
    lap(out, frame)
    let_go(out)
    shine(out, frame)
    out[np.arange(ROWS)[:, None] + TOP < shore()[None]] = 0

    return Image.fromarray(out)


def lap(out, frame):
    """The line of light where the water meets what stands in it, and nothing where it meets only water."""
    x, edge = np.arange(WIDE), shore() - TOP
    near = over(lee=False)[np.clip(shore(), 0, 215), x, 3] > 0
    for by in range(1, 5):
        near = near | np.roll(near, 1) | np.roll(near, -1)

    lit = np.sin(x / 3.1 + frame * np.pi / 2) + noise((WIDE, 8), (9, 8), 3)[0] * 1.4 > -0.35
    # over the slabs in the vaults its edge is under the water, where no line of light can be
    near &= (x < SUNK[0] + BEFORE) | (x >= SUNK[1] + BEFORE)
    out[edge[near & lit], x[near & lit], :3] = LINE
    out[edge[near & ~lit] + 1, x[near & ~lit], :3] = FOAM
    out[edge[~lit], x[~lit]] = 0
    open_water = noise((WIDE, 8), (23, 8), 9 + frame)[0]
    for row, most in ((0, -9), (1, -9), (2, -0.2), (3, 0.35)):
        gone = ~near & (open_water > most) & (edge == 0)
        out[row, gone] = 0


def let_go(out, reach=26):
    """Its right end goes out in dashes into the crossing's lake."""
    left = np.arange(WIDE)[None] - (WIDE - reach)
    grain = noise((WIDE, ROWS), (15, 1.3), 61) * 0.5 + 0.5
    out[(left > 0) & (left / reach > grain)] = 0


def shine(out, frame):
    """Short lines of light that open and close from frame to frame."""
    grain = noise((WIDE, 64), (8, 1.4), 31)
    far = noise((WIDE, 64), (80, 20), 32)
    for row in range(3, ROWS):
        lit = grain[(row * 2 + (row % 3) * frame) % 64] + far[row] * 0.7 > 0.94 + row * 0.008
        out[row, lit & (out[row, :, 3] > 0), :3] = GLINT if row < 13 else FOAM
