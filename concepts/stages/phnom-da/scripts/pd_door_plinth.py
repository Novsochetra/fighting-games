"""The near face of the tower's plinth, laid stone by stone, and the weathered plaster on the tower's
wall behind whoever stands on it. One shadow, the porch's, lies over the face with one clean edge; past
it the water throws the gold sky back up on the courses. Rows and columns are the sprite's own."""
import random

import numpy as np
from PIL import Image

from pd_door_light import folded

LEDGE = 229
# the courses under the ledge: first row under it, last; and the column the stair leaves each free from
COURSES = ((3, 11, 67), (11, 17, 67), (17, 23, 57), (23, 33, 57))
LIT = np.array([(92, 74, 66), (134, 114, 92), (166, 144, 112), (190, 164, 122), (222, 192, 136), (250, 218, 150)], float)
SHADE = np.array([(64, 54, 58), (90, 78, 74), (110, 96, 86), (126, 110, 94), (148, 128, 102), (176, 150, 112)], float)
BOUNCE = np.array((214, 160, 92), float)
# the shadow's edge on the first course, and how far it leans to the right a row
EDGE, LEAN = 112, 0.42
STAIR_SHADE = 7
# the plaster: its first column, the rows over the ledge its foot is on and its top is about
PLASTER_FROM, SOCLE, HEAD = 124, 26, 76
LIME = np.array([(72, 60, 64), (92, 78, 76), (110, 94, 86), (126, 108, 95), (146, 126, 106)], float)
# the wall's courses under it: every so many rows, and how much of each length the lime has filled
COURSE, FILLED = 12, 0.4
LUMA = np.array([0.299, 0.587, 0.114])
# the lamp in the door: where it burns, and what it lights outside: from the far jamb to the first of
# the wall, and from a fighter's waist down to the ledge; [reach, how much]
LAMP, LAMP_WARMTH = (84, 212), ((62, 0.16), (46, 0.3), (28, 0.5))
LAMP_FROM, LAMP_TO, LAMP_ROWS = 90, 172, (164, 232)
AMBER = np.array((255, 160, 74), float)


def is_green(colour):
    return colour[..., 1].astype(int) > colour[..., 0].astype(int) + 4


def blocks(row_count, first, last, rng):
    """One course as tones 0 to 5: stones of their own lengths, a lit top and left, a joint of shade."""
    tones = np.zeros((row_count, last))
    x = first - rng.randint(0, 9)
    while x < last:
        wide = rng.randint(17, 34) if row_count > 7 else rng.randint(24, 46)
        here = slice(max(x, first), min(x + wide, last))
        tones[:, here] = 2.4 + rng.uniform(-0.45, 0.45)
        tones[0, here] = 4.6
        tones[1, here] = 3.4
        tones[-1, here] = 0
        if x >= first:
            tones[1:-1, x] = 3.8
        if x + wide <= last:
            tones[1:, x + wide - 1] = 0
        # a worn corner or a hollow, never a loose speck
        if row_count > 7 and wide > 20 and here.stop - here.start > 16:
            at = here.start + rng.randint(4, 9)
            tones[3:5, at:at + rng.randint(4, 7)] -= 0.9
        x += wide

    return tones


def worn(tones, first, seed):
    """Weather in patches a few pixels wide, and here and there a stone's upper edge gone."""
    height, width = tones.shape
    broad, fine = noise(width, height, 7, seed), noise(width, height, 2, seed + 1)
    face = (tones > 1) & (np.arange(width) >= first)
    tones[face] += (((broad - 0.5) * 2.2 + (fine - 0.5) * 1.5)[face]).round(1)
    broken = noise(width, 1, 5, seed + 2)[0] > 0.72
    tones[0, broken] = np.minimum(tones[0, broken], 2.4)

    return tones


def plinth_face(values):
    rng = random.Random(14)
    width = values.shape[1]
    for i, (top, foot, first) in enumerate(COURSES):
        tones = worn(blocks(foot - top, first, width, rng), first, 40 + i * 5)
        for row in range(top, foot):
            for x in range(first, width):
                if not values[LEDGE + row, x, 3] or is_green(values[LEDGE + row, x, :3]):
                    continue
                values[LEDGE + row, x, :3] = face_colour(tones[row - top, x], row, x - first, x)

    return values


def face_colour(tone, row, past_stair, x):
    edge = EDGE + row * LEAN
    dark = x > edge or past_stair < STAIR_SHADE - row // 6
    step = tone - (0.9 if row < 6 else 0)
    ramp = SHADE if dark else LIT
    colour = ramp[int(np.clip(round(step), 0, 5))]
    if not dark:
        return colour.round()

    return (colour + (BOUNCE - colour) * (0, 0.1, 0.2)[row * 3 // 34]).round()


def noise(width, height, cell, seed):
    """Smooth, 0 to 1."""
    grid = np.random.default_rng(seed).random((height // cell + 3, width // cell + 3))
    rows, columns = np.mgrid[0:height, 0:width] / cell
    y, x = rows.astype(int), columns.astype(int)
    down, across = rows - y, columns - x
    top = grid[y, x] * (1 - across) + grid[y, x + 1] * across
    low = grid[y + 1, x] * (1 - across) + grid[y + 1, x + 1] * across

    return top * (1 - down) + low * down


def limed(values):
    """Old lime on the brick from the socle to over a fighter's head, ragged along its top, flaked off
    in patches whose lower lips are in shade; the brick's courses show through it faintly."""
    width = values.shape[1] - PLASTER_FROM
    first, last = LEDGE - HEAD - 16, LEDGE - SOCLE
    broad, fine = noise(width, last - first, 13, 5), noise(width, last - first, 4, 8)
    rise = noise(width, 1, 15, 3)[0] * 26 + noise(width, 1, 5, 4)[0] * 9
    rows = np.arange(last - first)[:, None]
    lime = (rows > 34 - rise) & (broad + fine * 0.35 < 0.84)
    spot = values[first:last, PLASTER_FROM:]
    lime &= spot[..., 3] > 0

    light = spot[..., :3] @ LUMA
    across = np.arange(width) / width
    stained = noise(width, 1, 4, 12)[0] * np.clip(1 - rows / 26, 0, 1)
    tone = 2.9 - across + (fine - 0.5) * 1.7 + (broad - 0.45) * 2 + (light - light.mean()) / 30 - stained * 1.3
    course = (rows + 3) % COURSE
    shown = noise(width, 1, 11, 23)[0] + fine * 0.3 > FILLED
    tone -= ((course == 0) & shown) * 1.7
    tone += ((course == 1) & shown) * 0.7
    over = lime & ~np.pad(lime, ((1, 0), (0, 0)))[:-1]
    under = lime & ~np.pad(lime, ((0, 1), (0, 0)))[1:]
    tone[over], tone[under] = 3, 0
    spot[lime, :3] = LIME[np.clip(tone.round(), 0, 4).astype(int)][lime]
    # a flake's lip shades the brick under it
    lip = np.pad(under, ((1, 0), (0, 0)))[:-1] & ~lime & (spot[..., 3] > 0)
    spot[lip, :3] = spot[lip, :3] * 0.6

    return values


def lamp_out(values):
    """The lamp's light out of the door, on the jamb past it, the threshold and the first of the wall:
    three steps of it, each stone as much as it faces it, so none of it hangs in the air."""
    first, last = LAMP_ROWS
    rows, columns = np.mgrid[first:last, LAMP_FROM:LAMP_TO]
    ragged = noise(LAMP_TO - LAMP_FROM, last - first, 3, 21) * 10
    apart = np.hypot(columns - LAMP[0], (rows - LAMP[1]) * 1.35) + ragged
    share = np.zeros(apart.shape)
    for reach, much in LAMP_WARMTH:
        share[apart < reach] = much

    spot = values[first:last, LAMP_FROM:LAMP_TO]
    faces = np.clip((spot[..., :3] @ LUMA - 34) / 90, 0, 1)
    lit = spot[..., :3] + AMBER * (share * (0.25 + 0.75 * faces))[..., None] * 0.62
    solid = spot[..., 3] > 0
    spot[solid, :3] = np.clip(lit, 0, 255)[solid].round()
    values[first:last, LAMP_FROM:LAMP_TO] = np.asarray(folded(Image.fromarray(spot.copy()), 40))

    return values
