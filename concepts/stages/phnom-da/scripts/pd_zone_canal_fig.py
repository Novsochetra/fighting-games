"""The fig that has split the water gate's tall pier: it grew out of the pier's right shoulder, under the capstone,
and has leaned to the storm's lee ever since; its crown gives a pixel or two in the gusts. It has a picture of its
own, laid over the gate's from the gate's column LEFT on, row for row."""
import numpy as np

from pd_art import graded, painting, pieces
from pd_back_water_kit import picture_of
from pd_zone_canal_gate_bricks import HEIGHT, HIGH
from pd_zone_canal_gate_growth import ROOT
from pd_zone_canal_limbs import limb
from pd_zone_canal_things import curve, drawn

LEFT, WIDTH = 160, 100
# where the painted crown's own stem takes the trunk over, on this picture and on its own
STEM = (58, HIGH + 12)
CROWN_STEM = (25, 35)
# how far the wind has it, frame by frame: rows over this are pushed right by one, over that by one more
GIVES = [(), (HIGH + 6,), (HIGH + 8, HIGH - 6)]
AERIAL = [((45, HIGH + 17), 26), ((50, HIGH + 15), 14), ((62, HIGH + 11), 19)]


def fig(frame):
    pixels = drawn(WIDTH, HEIGHT)
    trunk(pixels)
    out = picture_of(pixels)
    top = crown()
    out.alpha_composite(top, (STEM[0] - CROWN_STEM[0], STEM[1] - CROWN_STEM[1]))
    pixels = np.array(out)
    for index, (head, long) in enumerate(AERIAL):
        aerial(pixels, head, long, index)

    return picture_of(given(pixels, GIVES[frame]))


def crown():
    """The crown of the painted hill shrine's fig, without the shrine."""
    whole = pieces(painting('foot-mid', 330))[3].crop((14, 40, 72, 84))
    pixels = np.array(graded(whole, (0.62, 0.72, 0.72), 0.74))
    red = pixels[..., 0].astype(int) > pixels[..., 1].astype(int) + 14
    pixels[red] = 0
    pixels[36:] = 0
    pixels[31:, :20] = 0

    return picture_of(pixels)


def trunk(pixels):
    """Out of the wall and up: thick at the bricks it has pushed apart, a second stem grown along its belly."""
    lower = limb(pixels, [(25, HIGH + 31), (35, HIGH + 28), (44, HIGH + 23)], (4, 2), 32)
    upper = limb(pixels, [(24, HIGH + 25), (34, HIGH + 25), (47, HIGH + 20), STEM], (7, 3.2), 31)
    for on in (lower, upper):
        light = pixels[on][:, :3].astype(int).sum(-1)
        pixels[on, :3] = np.array(ROOT)[np.digitize(light, (180, 300, 400))]
        for row, x in np.argwhere(on):
            if row + 1 < HEIGHT and not on[row + 1, x]:
                pixels[row, x] = (*ROOT[0], 255)
            elif not on[row - 1, x]:
                pixels[row, x] = (*ROOT[3], 255)


def aerial(pixels, head, long, seed):
    """A thread of root let down from the trunk, slack in the wind, its end free."""
    x, y = head
    for step in range(long):
        column = x + round(3.2 * (step / 26) ** 1.6 + 0.6 * np.sin(step / 3 + seed))
        if y + step < HEIGHT and not pixels[y + step, column, 3]:
            pixels[y + step, column] = (*ROOT[2 if step < long * 0.6 else 1], 255)


def given(pixels, rows):
    for row in rows:
        pixels[:row, 1:] = pixels[:row, :-1].copy()

    return pixels


# the roots that hold it, from the shoulder over the pier's face: bends (column, rows under the capstone's top) on
# the gate's own picture, counted from its kerb, and how thick each starts
ROOTS = [(((166, 26), (156, 19), (148, 27), (146, 44)), 3), (((168, 25), (158, 28), (150, 42), (154, 60), (146, 77)), 5),
         (((167, 28), (165, 40), (158, 54), (162, 66), (157, 79)), 4), (((171, 26), (174, 40), (168, 56), (172, 75)), 3),
         (((151, 40), (145, 50), (148, 66)), 2), (((160, 52), (166, 62), (165, 74)), 2)]


def gripped(pixels, top, root):
    """The roots over the pier, by the gate's own `root`; the bricks about the shoulder split and dark."""
    for points, _ in ROOTS[:2]:
        for x, y in curve([(x, top + down) for x, down in points[:2]]):
            crack = pixels[max(y - 2, top + 8):y, x]
            crack[:, :3] = crack[:, :3] * 0.5
    for points, thick in ROOTS:
        root(pixels, [(x, top + down) for x, down in points], thick)
