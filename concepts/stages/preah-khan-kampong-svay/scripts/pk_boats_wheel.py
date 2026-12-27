"""The cart's wheel, turning: the painted rim and hub stay, and the twelve spokes and the rim's joints are
drawn anew at each step.
"""
import numpy as np

from pk_boats_lib import LINE

MIDDLE = (77.5, 113)
HUB, INNER, OUTER = 7.6, 22.6, 30.5
SPOKES = 12
JOINTS = 6
HALF = 2.5
WOOD = [(60, 52, 50), (104, 80, 56), (146, 108, 66), (186, 138, 80), (222, 174, 102)]
BEHIND = [(26, 30, 38), (38, 40, 46), (50, 50, 52)]


def polar(shape, origin):
    ys, xs = np.mgrid[:shape[0], :shape[1]]
    x, y = xs + 0.5 - MIDDLE[0] - origin[0], ys + 0.5 - MIDDLE[1] - origin[1]

    return np.hypot(x, y), np.arctan2(y, x)


def emptied(cart, origin):
    """The wheel's window without spokes: the cart's dark side behind its upper half, air behind the lower."""
    radius, _ = polar(cart.shape, origin)
    rows = np.arange(cart.shape[0])[:, None] - origin[1]
    window = (radius > HUB) & (radius < INNER)
    grain = (np.arange(cart.shape[0])[:, None] * 7 + np.arange(cart.shape[1]) // 9) % 11
    for tone, share in ((1, grain < 11), (0, grain < 4), (2, grain == 9)):
        cart[window & (rows < 116) & share] = (*BEHIND[tone], 255)
    cart[window & (rows >= 116) & (rows < 118)] = LINE
    cart[window & (rows >= 118)] = 0

    return cart


def spoke_tone(across, angle):
    """Lighter on the edge that looks up and to the sun on the right."""
    lit = np.sin(angle) * 0.5 - np.cos(angle) * 0.86
    side = -across * lit

    return np.where(abs(across) > HALF - 0.95, -1, np.where(side > 0.5, 3, np.where(side < -0.6, 1, 2)))


def turned_wheel(cart, turn, origin):
    """`turn` in degrees, the way the hands of a clock go: the cart rolls to the right."""
    radius, angle = polar(cart.shape, origin)
    window = (radius > HUB) & (radius < INNER)
    step = 2 * np.pi / SPOKES
    near = np.round((angle - np.radians(turn)) / step)
    lean = near * step + np.radians(turn)
    off = angle - lean
    across = radius * np.sin(off)
    tone = spoke_tone(across, lean)
    on = window & (abs(across) <= HALF)
    cart[on & (tone < 0)] = LINE
    for i, colour in enumerate(WOOD):
        cart[on & (tone == i)] = (*colour, 255)
    ringed_window = window & ((radius > INNER - 1.1) | (radius < HUB + 1))
    cart[ringed_window] = LINE

    joint = 2 * np.pi / JOINTS
    gap = (angle - np.radians(turn + 15) + joint / 2) % joint - joint / 2
    rim = (radius >= INNER) & (radius < OUTER - 1.4) & (abs(gap * radius) < 0.8)
    cart[rim, :3] = (cart[rim, :3] * 0.5).astype(np.uint8)

    return cart
