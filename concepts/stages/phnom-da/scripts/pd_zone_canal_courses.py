"""The far bank's tiled roofs, whose painted lattice turns into a checkerboard at this size, laid again in
level courses."""
import numpy as np
from PIL import Image

from pd_back_water_fields import tones

# first and last row, the course the eave breaks at, and four tones from a course's shade to a pale tile
ROOFS = {
    'low-small': ((2, 21), 16, tones('3f5054', '4a5c5f', '54676a', '62766f')),
    'low-red': ((5, 31), 23, tones('5e4749', '735350', '7f5c56', '90695d')),
}


def lattice(name, pixels):
    """Where the tiles are: never the gable boards at the roof's edges, nor the ridge."""
    (top, foot), eave, _ = ROOFS[name]
    rgb = pixels[..., :3].astype(int)
    inside = pixels[..., 3] > 200
    if name == 'low-red':
        inside &= rgb[..., 0] > rgb[..., 2] + 4
    else:
        for _ in range(2):
            inside[:, 1:-1] &= inside[:, :-2] & inside[:, 2:]
    inside[:top] = inside[foot:] = inside[eave] = False

    return inside


def coursed(name, picture):
    """Courses three rows deep: a shade under each, tiles two to four wide in two close tones."""
    if name not in ROOFS:
        return picture

    pixels = np.array(picture)
    (top, _), _, tiles = ROOFS[name]
    chance = np.random.default_rng(17)
    inside = lattice(name, pixels)
    for row in np.flatnonzero(inside.any(1)):
        course, down = divmod(row - top, 3)
        if down == 0:
            laid = np.repeat(chance.choice((1, 1, 2, 2, 3), pixels.shape[1] // 3 + 1), 3)[:pixels.shape[1]]
            laid = np.roll(laid, course % 3)

        tone = np.zeros_like(laid) if down == 2 else laid
        pixels[row, inside[row], :3] = np.array(tiles)[tone][inside[row]]

    return Image.fromarray(pixels)
