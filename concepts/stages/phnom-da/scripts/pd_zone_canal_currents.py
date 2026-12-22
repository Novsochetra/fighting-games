"""The flood going by in the old canal, right to left: tongues of ochre silt in its middle water, and what
trails from each foot of the water gate, a pillow of foam against it and a V that opens downstream."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_fx_tools import long_runs, looped, wavy
from pd_zone_canal_gate_bricks import LINE, WIDTH
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT

OCHRE = np.array(tones('7a6a48', '907c56', 'a5946c', 'bab08c'), float)
RUN = (512, 17)


def silt_run(frame):
    """Long strokes of the fields' mud, close together in tongues with open water between them."""
    width, deep = RUN
    shape = (deep, width)
    tongues = wavy(shape, 120, 5, 901) * 0.9
    strokes = looped(shape, 40, 0.8, 903, frame) * 0.7
    near = np.linspace(-0.1, 0.32, deep)[:, None]
    laid = tongues + strokes + near
    tone = np.clip(np.round(1.1 + looped(shape, 24, 0.9, 907, frame) * 1.1), 0, 3).astype(int)
    out = np.zeros((*shape, 4))
    out[..., :3] = OCHRE[tone]
    out[..., 3] = np.where(long_runs(laid > 0.02, 5), np.where(laid > 0.6, 205, 130), 0)

    return picture_of(out)


# each foot's outer columns on the gate's picture, and how far its V trails
FEET = [((8, 58), 34), ((88, 138), 44), ((150, 210), 40)]
TRAIL = 46
WASH_FRAMES = 6
WASH_TOP = LINE - 5


def gate_wash(frame):
    """Laid over the gate's own picture, `TRAIL` wider at its left; its first row is the gate's WASH_TOP."""
    pixels = drawn(WIDTH + TRAIL, 14)
    line = LINE - WASH_TOP
    for (left, right), long in FEET:
        pillow(pixels, (right + TRAIL, line), frame)
        arm(pixels, (left + TRAIL, line + 1), (long, 6), frame)
        arm(pixels, (left + TRAIL + 2, line - 1), (long * 0.7, -2), frame + 2)
        eddies(pixels, (left + TRAIL, line + 2), long, frame)

    return picture_of(pixels)


def pillow(pixels, foot, frame):
    """The water heaped against the upstream side."""
    x, line = foot
    high = (2, 3, 3, 2, 1, 2)[frame % WASH_FRAMES]
    for step in range(9):
        column = x + step - 2
        if not 0 <= column < pixels.shape[1]:
            continue

        rise = round(high * max(0, 1 - step / 6))
        if (step + frame) % 5 or step < 3:
            pixels[line - rise, column] = (*SILT[3], 235 - step * 18)
        if rise > 1:
            pixels[line - rise + 1:line + 1, column] = (*SILT[2], 200)


def arm(pixels, start, reach, frame):
    """One side of the V in dashes that run downstream, longer apart the further they have gone."""
    (x, row), (long, down) = start, reach
    for step in range(int(long)):
        share = step / long
        on = (step - frame * 2) % 12 < 9 - share * 6
        column, across = x - step, round(row + down * share ** 0.8)
        if on and 0 <= column < pixels.shape[1] and 0 <= across < pixels.shape[0]:
            pixels[across, column] = (*SILT[3 if share < 0.5 else 2], round(245 * (1 - share * 0.7)))
            if down > 0 and share < 0.4 and across + 1 < pixels.shape[0]:
                pixels[across + 1, column] = (*SILT[1], 170)


def eddies(pixels, start, long, frame):
    x, row = start
    for which, (away, down, wide) in enumerate(((4, 0, 9), (13, 1, 11), (22, 2, 8), (30, 3, 10))):
        left = x - away - wide - (frame + which * 2) % 6
        for column in range(max(0, left), max(0, left + wide - (frame + which) % 3)):
            if away < long and row + down < pixels.shape[0] and not pixels[row + down, column, 3]:
                pixels[row + down, column] = (*OCHRE[2 if which % 2 else 1].astype(int), 190)
