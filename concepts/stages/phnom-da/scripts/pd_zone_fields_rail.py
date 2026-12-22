"""The watch stage's rail to break, whole and burst: sheaves of the farmers' ripe rice hung by their stalks to dry
over a bamboo rail, and between them gourds on cords. Two more frames of the mission's breakables, after the
first thirty-four; only they are written.

    ~/flux3-env/bin/python pd_zone_fields_rail.py
"""
import numpy as np
from PIL import Image

from pd_dress_water_bamboo import BAMBOO
from pd_kit_matter import ramp
from pd_zone_fields_loads import CORD, FRAME, SHEET, TALL, heap, laid
from pd_zone_fields_props import outlined
from pd_zone_fields_tools import blank, line, picture

FIRST = 34
STALK = ramp('#4f4224', '#77642f', '#a08a44', '#c4ad5e', '#dfcd86')
EAR = ramp('#5b4526', '#846433', '#aa8545', '#c9a75f', '#e4cc8c')
TAN = ramp('#4a3322', '#7a5636', '#a87c4a', '#cda066', '#ecca90')
GREEN = ramp('#363a26', '#565c36', '#7b8148', '#a0a462', '#c8c98c')
RAIL, FLOOR = 7, 29
# what hangs from the rail: each sheaf's middle, length, and how far its foot swings; each gourd's middle, first
# row, shape (its half breadth row by row, from its stalk down) and skin
SHEAVES = ((11, 21, -1), (29, 22, 1))
GOURDS = (
    (20, 11, (0, 1, 2, 2, 2, 1, 1, 2, 3, 3, 3, 3, 3, 2), TAN),
    (38, 11, (0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 2, 1), GREEN),
)
# the stalks of a sheaf from its lit side to its dark one, by their tones
STRANDS = (3.0, 4.0, 2.4, 3.6, 3.0, 1.9, 3.1, 1.8, 2.4, 1.2, 1.6)


def cane(out, start, end, upright=False):
    """A length of bamboo three pixels thick, a joint every nine: `start` and `end` are its two ends."""
    (x, y), long = start, (end[1] - start[1] if upright else end[0] - start[0])
    for step in range(long):
        joint = (step + x + y) % 9 == 4
        for i, letter in enumerate('dds' if joint else 'hmd'):
            row, column = (y + step, x + i) if upright else (y + i, x + step)
            if 0 <= row < TALL and 0 <= column < FRAME:
                out[row, column] = (*BAMBOO[letter], 255)

    return out


def sheaf(out, middle, top, long, swing):
    """A sheaf hung by its stalks: their cut ends over the rail, a tie under it, then the stalks straight
    down and the heavy ears at their foot, bent out, no two of one length."""
    rough = np.random.default_rng(middle)
    for i in range(-5, 6):
        ends = long - round(abs(i) ** 1.6 * 0.3) - int(rough.integers(0, 3))
        for step in range(ends):
            share = max(0, step - 5) / (long - 5)
            column = round(middle + i * (0.42 + 0.5 * min(1, share * 1.3)) + swing * share)
            ear = step > ends - 8 - abs(i) // 2
            tone = STRANDS[i + 5] + ((step + abs(i) * 2) % 4 == 0) * ear * 1.1
            out[top + step, column] = (*(EAR if ear else STALK)[int(np.clip(round(tone), 0, 4))].astype(int), 255)
    out[top + 6:top + 8, middle - 2:middle + 3] = [[(*CORD[0], 255)], [(*CORD[1], 255)]]

    return out


def gourd(out, middle, top, halves, colours):
    """A gourd, lit on its left, one small light on its belly."""
    for step, half in enumerate(halves):
        for side in range(-half, half + 1):
            tone = 2.8 - side / max(1, half) * 1.2 - (step > len(halves) - 4) * 0.8
            out[top + step, middle + side] = (*colours[int(np.clip(round(tone), 0, 4))].astype(int), 255)
    out[top + 9, middle - 2] = (*colours[4].astype(int), 255)

    return out


def whole(spec):
    """A gourd by itself, off its cord."""
    _, _, halves, colours = spec

    return gourd(blank(2 * max(halves) + 1, len(halves)), max(halves), 0, halves, colours)


def hung():
    out = blank(FRAME, TALL)
    for left in (3, 43):
        cane(out, (left, 5), (left, FLOOR), upright=True)
        cane(out, (left - 2, FLOOR - 3), (left + 5, FLOOR - 3))
    for spec in SHEAVES:
        sheaf(out, spec[0], RAIL - 2, *spec[1:])
    for spec in GOURDS:
        gourd(line(out, (spec[0], RAIL), (spec[0], spec[1]), CORD[0]), *spec)

    return outlined(cane(out, (1, RAIL), (47, RAIL)))


def fallen():
    """The rail down: one post still up, its cane aslant from it over a sheaf that lies burst, a gourd rolled
    off and one split, grain run out."""
    out = blank(FRAME, TALL)
    cane(out, (41, 12), (41, FLOOR), upright=True)
    cane(out, (39, FLOOR - 3), (46, FLOOR - 3))
    heap(out, (12, FLOOR, 10, 4), EAR, 742)
    laid(out, np.rot90(sheaf(blank(13, 23), 6, 0, 23, 0)), 8, FLOOR + 1)
    for step in range(30):
        row = round(27 - step * 0.42)
        out[row:row + 3, 12 + step] = [(*BAMBOO[letter], 255) for letter in ('dds' if step % 9 == 4 else 'hmd')]
    laid(out, np.rot90(whole(GOURDS[0]), -1), 27, FLOOR)

    return outlined(out)


def frames():
    return picture(hung()), picture(fallen())


if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    done = Image.new('RGBA', (max(sheet.width, (FIRST + 2) * FRAME), TALL))
    done.paste(sheet, (0, 0))
    for i, frame in enumerate(frames()):
        done.paste(frame, ((FIRST + i) * FRAME, 0))
    done.save(SHEET, optimize=True)
    print(SHEET.name, done.size)
