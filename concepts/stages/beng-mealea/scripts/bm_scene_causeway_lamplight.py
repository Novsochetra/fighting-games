"""The clay lamp's light in the walled-up vault. It falls stone by stone, never in a mix of its colour with the stone's
own: full on the few round the niche, brick on the ones beside them, dull red on the last, and of the wall in front only
on the faces that are turned to the flame."""
import numpy as np
from scipy.ndimage import label

from bm_scene_causeway_block import INK, moved

STONY = ('stone', 'odd_stone')
# how far off a stone lies (1 is as far as the lamp reaches), its ink there and how much lighter it is
WALL = ((0.34, 2.6), (0.62, 1.3), (0.92, 0.2))
# the wall in front, nearer to the eye and side on to the flame: how light the edge is that is turned to it
FRONT = ((0.6, 3.6), (0.95, 2.4))


def stones(sheet, on):
    """Every stone in `on` by itself, as the joints round it part it from the next."""
    parts, count = label(on & (sheet.tone > 0.45))

    return (parts == i for i in range(1, count + 1))


def lamplight(sheet, spot, reach, room):
    """The light of the lamp at `spot` on the wall behind it, `room` from and to, before anything stands in front."""
    x, y = spot
    rows, columns = np.mgrid[0:sheet.tone.shape[0], 0:sheet.tone.shape[1]]
    far = np.hypot((columns - x) / reach[0], (rows - y) / reach[1])
    stony = sheet.solid & np.isin(sheet.ink, [INK[name] for name in STONY]) & (abs(columns - x) < 60) & (abs(rows - y) < 50)
    inside = (columns >= room[0]) & (columns < room[1])
    for one in stones(sheet, stony & inside):
        off = far[one].mean() * 0.6 + far[one].min() * 0.4
        light = next((up for until, up in WALL if off < until), None)
        if light is not None:
            sheet.ink[one] = INK['lamplit']
            sheet.tone[one] += light - np.clip(far[one] - off, -0.4, 0.6) * 1.6


def on_the_front(sheet, spot, reach, room):
    """What of it lies on the stones round the opening, once they are laid; `room` from and to."""
    x, y = spot
    rows, columns = np.mgrid[0:sheet.tone.shape[0], 0:sheet.tone.shape[1]]
    far = np.hypot((columns - x) / reach[0], (rows - y) / reach[1])
    stony = sheet.solid & np.isin(sheet.ink, [INK[name] for name in STONY]) & (columns >= room[0]) & (columns < room[1]) & (abs(rows - y) < 40)
    for one in stones(sheet, stony):
        side = 1 if columns[one].mean() < x else -1
        # the two last columns before the joint, and below the lamp's height none of the underside
        turned = one & ~(moved(one, 0, side) & moved(one, 0, 2 * side))
        turned |= one & ~moved(one, 1, 0) & (rows < y - 8)
        nearest = far[one].min()
        for reach, light in reversed(FRONT):
            part = turned & (far < reach) & (nearest < reach - 0.1)
            sheet.ink[part], sheet.tone[part] = INK['lamplit'], light
