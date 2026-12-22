"""The ox-cart sunk in the breach: the near layer's own cart with a bed of boards over its near wheel to run
across, its far wheel's rim seen between the spokes, and over the bed what is left of its side."""
import numpy as np
from PIL import Image

from pd_art import painting
from pd_dress_water_decks import planks
from pd_dress_water_finish import few, no_pink
from pd_dress_water_paint import fields
from pd_kit_matter import noise, ramp
from pd_zone_fields_cloth import ringed_same
from pd_zone_fields_props import EDGE
from pd_zone_fields_tools import bezier, blank, bodied, picture

HUB, RIM, SPOKES = (38, 33), 24, 12
WOOD = [(176, 164, 138), (142, 130, 108), (106, 96, 82), (74, 68, 62), (54, 48, 44)]
FAR = ((112, 108, 94), (84, 80, 70))
CANE = ramp('#4a3b29', '#6e5940', '#937a55', '#b59b6e', '#d0ba8c')


def about(shape, aside=(0, 0)):
    """How far each pixel lies from the hub, and which way."""
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]]
    across, down = columns - HUB[0] - aside[0], rows - HUB[1] - aside[1]

    return np.hypot(across, down), np.arctan2(down, across)


def wheeled(out):
    """Inside its rim the painting has the night. The wheel is spoked anew, and the breach's own water is
    seen through it, and past that the rim of the far wheel; each spoke has one brown line down its shaded
    side, the hub a bright lip and a dark bore."""
    away, turn = about(out.shape)
    out[away < RIM - 3] = 0
    far, _ = about(out.shape, (7, -2))
    out[(away < RIM - 3) & (np.abs(far - RIM + 4) < 1.7)] = (*FAR[0], 255)
    out[(away < RIM - 3) & (np.abs(far - RIM + 5.4) < 0.7)] = (*FAR[1], 255)
    for which in range(SPOKES):
        angle = 0.13 + which * 2 * np.pi / SPOKES
        off = np.angle(np.exp(1j * (turn - angle))) * away
        side = 1 if np.cos(angle) > 0 else -1
        body = (away < RIM - 3) & (away > 3) & (np.abs(np.angle(np.exp(1j * (turn - angle)))) < 1)
        out[body & (np.abs(off - side * 1.2) < 0.8)] = (*EDGE, 255)
        out[body & (np.abs(off) < 0.95)] = (*WOOD[1 if np.sin(angle) < -0.2 else 2 if np.cos(angle) < 0.5 else 3], 255)
    for reach, tone in ((6.2, 4), (5.2, 2), (3.4, 1), (2.2, 4)):
        out[away < reach] = (*WOOD[tone], 255)
    out[(away < 5.2) & (away > 3.4) & (np.sin(turn + 0.8) > 0.2)] = (*WOOD[3], 255)

    return out


def ox_cart():
    cart = np.asarray(painting('fields-near-r2', 456).crop((162, 134, 240, 186))).copy()
    cart[:16, :12] = 0
    cart[:16, 60:] = 0
    # its axle is broken short, or it lies across the bank the cart is sunk against
    for row, bite in enumerate((3, 1, 2, 0, 4, 2, 3, 1, 2)):
        cart[26 + row, 78 - bite:] = 0
    out = Image.new('RGBA', (80, 57))
    out.alpha_composite(fields(no_pink(Image.fromarray(cart))), (2, 5))
    out = Image.fromarray(wheeled(np.asarray(out).copy()))
    out.alpha_composite(planks(64, 30), (8, 0))

    return few(out, 30)


def wicker(out, box, seed):
    """The woven side between two stakes: split cane over and under, its lower right corner torn away."""
    left, right, top, foot = box
    wear = noise((64, 32), (5, 3), seed)
    torn = np.interp(np.arange(right - left), (0, 9, 15, right - left - 1), (foot, foot - 1, foot - 6, foot - 9))
    for i, column in enumerate(range(left, right)):
        for row in range(top + i // 7, round(torn[i] + wear[0, i] * 1.6)):
            tone = 2.5 + (0.9, 0.1, -0.9)[(column + (row // 2) * 2) % 3] - (row % 2) * 0.5 + wear[row, column] * 0.6
            out[row, column] = (*CANE[int(np.clip(round(tone), 0, 4))].astype(int), 255)

    return out


def cart_side():
    """What is left of the cart's side: two stakes that lean out with their rail and the wicker between
    them, the rail snapped past the second, and the third stake alone."""
    size = (54, 24)
    out = ringed_same(wicker(blank(*size), (6, 27, 10, 22), 45))
    for start, end, wide in (((7, 24), (4, 5), 3.2), ((28, 24), (30, 6), 3.2), ((45, 24), (49, 12), 3)):
        stake = bodied(size, bezier(start, ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2), end), (wide, wide), WOOD)
        out = np.where(ringed_same(stake)[..., 3:] > 0, ringed_same(stake), out)
    rail = bodied(size, bezier((1, 8), (18, 9), (35, 12)), (3.6, 3.2), WOOD)
    # where it broke, its splinters are pale
    for row, reach in ((10, 34), (11, 36), (12, 35), (13, 33)):
        rail[row, reach:] = 0
        rail[row, reach - 2:reach] = (*WOOD[0], 255)
    rail = ringed_same(rail)

    return picture(np.where(rail[..., 3:] > 0, rail, out))
