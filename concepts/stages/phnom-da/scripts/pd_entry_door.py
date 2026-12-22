"""Banteay Srei's end door turned round, in the Drowned Fields' pewter daylight, for Phnom Da's way
in: a grey sky lights it from everywhere, so its sunlit front dulls and its shade opens a little to
slate, but its stone stays the rose-brown it is. The straw break low on the left leaves an edge of
light, the shaft at its right a wet gleam on the pediment and the plinth, and the lamp inside warms the
jambs and the top steps.

Turns banteay-srei.png round (its own twin has the court's sun on the wrong side) and writes
banteay-srei-out-mist.png beside it; Banteay Srei's own two pictures stay as they are.

    ~/flux3-env/bin/python pd_entry_door.py
"""
import numpy as np
from PIL import Image, ImageOps

from pd_door import DOORS, save
from pd_door_light import LUMA, folded, image, left_edges, pixels, toward

COLOURS = 30
GREYING = 0.32
PEWTER = np.array([218, 228, 226]) / 255
# the sun's contrast: how far bright stone falls back to the middle, and how far dark stone rises
MIDDLE, FLATTENED = 104, 0.36
SLATE, SHADE_BELOW, SHADE_SHARE = (66, 74, 84), 66, 0.3
STRAW, EDGE_SHARE = (232, 226, 188), 0.4
# the lamp inside keeps its own gold: [left, top, right, bottom] in the turned picture
LAMP = (212, 185, 219, 192)
LINE_ROWS = 2
# the doorway in the turned picture, how far the lamp's light reaches out of it, and its steps in the dark
DOORWAY, SPILL_REACH, SPILL = (205, 136, 231, 214), (40, 46), np.array((74, 34, 2))
WARMTH = ((25, (52, 40, 42)), (14, (76, 48, 38)), (7, (130, 75, 42)))
# rain on the stone: the pediment's edges toward the shaft, and the plinth's upper edge
GLEAM, PEDIMENT, PLINTH = (222, 226, 208), (190, 0, 268, 116), 225


def overcast(values):
    luma = values[..., :3] @ LUMA
    dulled = (values[..., :3] + (luma[..., None] - values[..., :3]) * GREYING) * PEWTER
    after = dulled @ LUMA
    bright = np.maximum(after - MIDDLE, 0) * FLATTENED

    out = np.dstack([dulled - bright[..., None], values[..., 3]])
    solid = values[..., 3] > 0
    toward(out, solid & (after < SHADE_BELOW), SLATE, SHADE_SHARE)
    toward(out, left_edges(solid) & (after > SHADE_BELOW), STRAW, EDGE_SHARE)

    return out


def right_edges(solid):
    return left_edges(solid[:, ::-1])[:, ::-1]


def rained_on(out):
    """The wet edges that face the shaft, and a broken line of it along the plinth."""
    solid = out[..., 3] > 0
    left, top, right, bottom = PEDIMENT
    facing = np.zeros_like(solid)
    facing[top:bottom, left:right] = (right_edges(solid) | left_edges(solid.T).T)[top:bottom, left:right]
    toward(out, facing, GLEAM, 0.5)

    columns = np.arange(out.shape[1])
    broken = np.sin(columns * 0.21) + np.sin(columns * 0.083 + 1) > -0.35
    ledge = np.zeros_like(solid)
    ledge[PLINTH, broken] = solid[PLINTH, broken]
    toward(out, ledge, GLEAM, 0.42)

    return out


def spilled(out):
    """The lamp's light in the dark round it, on the jambs and down the top steps."""
    left, top, right, bottom = DOORWAY
    y, x = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    luma = out[..., :3] @ LUMA
    solid = out[..., 3] > 0
    dark = solid & (luma < 52) & (x >= left) & (x < right) & (y >= top) & (y < bottom)
    lamp_x, lamp_y = (LAMP[0] + LAMP[2]) // 2, (LAMP[1] + LAMP[3]) // 2
    apart = np.hypot((x // 2 - lamp_x // 2) * 2, (y // 2 - lamp_y // 2) * 1.3)
    for reach, colour in WARMTH:
        out[dark & (apart < reach), :3] = colour

    far = np.hypot((x - lamp_x) / SPILL_REACH[0], (y - lamp_y - 6) / SPILL_REACH[1])
    share = np.clip(1 - far, 0, 1) * np.clip((luma - 40) / 60, 0, 1) * (solid & ~dark)
    out[..., :3] += SPILL * share[..., None]

    return out


def lamp_kept(out, values):
    left, top, right, bottom = LAMP
    flame = values[top:bottom, left:right]
    gold = flame[..., 0] - flame[..., 2] > 70
    out[top:bottom, left:right][gold] = flame[gold]

    return out


def without_line(values):
    """The painting drew the ground as a line two rows deep: only what is under the hall stays."""
    values[-LINE_ROWS:, values[-LINE_ROWS - 1, :, 3] == 0] = 0

    return values


if __name__ == '__main__':
    turned = without_line(pixels(ImageOps.mirror(Image.open(DOORS / 'banteay-srei.png').convert('RGBA'))))
    made = folded(image(lamp_kept(spilled(rained_on(overcast(turned))), turned)), COLOURS)
    save(made, 'banteay-srei-out-mist')
