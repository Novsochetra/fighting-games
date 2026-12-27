"""The mission's light, added onto the picture: halos and pools, each one hue falling off in flat rings, dithered between.
"""
import numpy as np

from pk_fx_lib import FX, cover, picture, save

SUN, AMBER, EMBER = 'ffe2a4', 'ffbe5c', 'ff6a24'


def lit(field, code, steps=9):
    rgb = np.broadcast_to(np.array(tuple(bytes.fromhex(code)), np.uint8), (*field.shape, 3))

    return picture(rgb, cover(field, steps))


def grid(width, height):
    y, x = np.mgrid[0:height, 0:width]

    return (x + 0.5) / width * 2 - 1, (y + 0.5) / height * 2 - 1


def halo(size, fall=1.7, height=None):
    x, y = grid(size, height or size)

    return np.clip(1 - np.hypot(x, y), 0, 1) ** fall


def pool(width, height):
    """Light lying on a floor: brightest along the top, where the floor catches it."""
    x, y = grid(width, height)

    return np.clip(1 - np.hypot(x, (y + 1) / 2), 0, 1) ** 1.2


LIGHTS = {
    'halo-sun': (halo(150, 1.5), SUN),
    'halo-amber': (halo(48), AMBER),
    'halo-candle': (halo(26, 1.4), AMBER),
    'halo-furnace': (halo(92, 1.6, 72), EMBER),
    'pool-amber': (pool(48, 9), AMBER),
    'pool-ember': (pool(76, 11), EMBER),
}


if __name__ == '__main__':
    for name, (field, code) in LIGHTS.items():
        save(lit(field, code), name)

    save(lit(halo(44), AMBER), 'glow-halo', FX.parent)
