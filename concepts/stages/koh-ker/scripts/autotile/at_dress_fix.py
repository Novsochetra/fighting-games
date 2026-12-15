"""Dressing mended for the quality rounds:

- the road's buried insets (`rd-inset-block`, `-boulder`, `-roots-a`, `-roots-b`) read as
  see-through in the earth: their contrast raised and each outlined in the earth's outline;
- the tiers' sockets (`tier-socket-a`, `-b`) read as slots with a red sill set bare in the wall:
  drawn as putlog holes in a stone surround (outline, a lit and a shaded frame, a dark recess, the
  red core's rubble at its foot, a lit sill);
- the cracks (`wall-crack-a`, `-b`) were navy on a honey wall: drawn in the joints' dark brown;
- cornices in each kit's stone: `top-cornice` for ride 2's wall, and tileable `ride-cornice-tier`,
  `-top`, `-summit` for the line where a ride's painted shaft hands over to the kit.

    python3 at_dress_fix.py   rewrites those pieces from the committed ones (git HEAD)
"""
import numpy as np
from PIL import Image

from at_dress import DRESS, committed
from at_kits import OUT

INSETS = ('rd-inset-block', 'rd-inset-boulder', 'rd-inset-roots-a', 'rd-inset-roots-b')
SOCKETS = ('tier-socket-a', 'tier-socket-b')
CRACKS = ('wall-crack-a', 'wall-crack-b')
RIDE_CORNICES = {'ride-cornice-tier': 'sandstone', 'ride-cornice-top': 'upper', 'ride-cornice-summit': 'summit'}
CRACK_DARK, CRACK_LIT = (78, 52, 36), (232, 210, 160)


def kit_tones(kit):
    atlas = np.asarray(Image.open(OUT / f'kit-auto-{kit}.png').convert('RGBA')).astype(np.float64)
    fill = atlas[48:64].reshape(-1, 4)
    fill = fill[fill[:, 3] > 0][:, :3]
    order = np.argsort(fill @ np.array([0.3, 0.55, 0.15]))

    return fill[order[0]], np.median(fill, axis=0), fill[order[int(len(order) * 0.95)]]


def contrasted(piece, amount):
    out = piece.astype(np.float64)
    solid = out[..., 3] > 0
    mean = out[solid][:, :3].mean(axis=0)
    out[solid, :3] = mean + (out[solid, :3] - mean) * amount
    out[solid, 3] = 255

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def outlined(piece, colour):
    out = piece.copy()
    solid = piece[..., 3] > 0
    padded = np.pad(solid, 1)
    inside = padded[:-2, 1:-1] & padded[2:, 1:-1] & padded[1:-1, :-2] & padded[1:-1, 2:]
    out[solid & ~inside, :3] = np.rint(colour).astype(np.uint8)

    return out


def socket_colour(x, y, size, stone, core):
    width, height = size
    dark, middle, light = stone
    if x in (0, width - 1) or y in (0, height - 1):
        return dark
    if y == height - 2:
        return light
    if x == 1 or y == 1:
        return light * 0.96
    if x == width - 2:
        return middle * 0.72
    if y == height - 3 and (x * 7) % 5 < 3:
        return core * (0.8 if x % 2 else 1.0)

    return dark * 0.55 + middle * 0.3 + core * 0.1


def socket(size, stone, core):
    width, height = size
    out = np.zeros((height, width, 4), dtype=np.uint8)
    for y in range(height):
        for x in range(width):
            if (x in (0, width - 1)) and (y in (0, height - 1)):
                continue

            out[y, x, :3] = np.clip(np.rint(socket_colour(x, y, size, stone, core)), 0, 255)
            out[y, x, 3] = 255

    return out


def cracked_brown(piece):
    out = piece.copy()
    solid = piece[..., 3] > 0
    dark = solid & (piece[..., :3].astype(int).sum(axis=2) < 300)
    out[dark, :3] = CRACK_DARK
    out[solid & ~dark, :3] = CRACK_LIT

    return out


def cornice(width, stone, ends=True):
    # a projecting course: lit top, its blocks, a lit lip, a dark undercut, a soft shadow under it
    dark, middle, light = stone
    rows = [light * 1.05, middle * 1.02, middle, middle * 0.94, light, dark, None]
    out = np.zeros((len(rows), width, 4), dtype=np.uint8)
    for y, colour in enumerate(rows):
        for x in range(width):
            if colour is None:
                out[y, x] = [28, 52, 64, 110]
                continue

            joint = 0 < y < 4 and x % 16 == 15
            out[y, x, :3] = np.clip(np.rint(dark * 0.6 + middle * 0.4 if joint else colour), 0, 255)
            out[y, x, 3] = 255
    if ends:
        out[:6, 0, :3] = out[:6, -1, :3] = np.rint(dark).astype(np.uint8)

    return out


def save(piece, name):
    Image.fromarray(piece, 'RGBA').save(DRESS / f'{name}.png', optimize=True)


if __name__ == '__main__':
    save(cornice(64, kit_tones('upper')), 'top-cornice')
    for name, kit in RIDE_CORNICES.items():
        save(cornice(64, kit_tones(kit), ends=False), name)
    earth_dark = kit_tones('earth')[0]
    for name in INSETS:
        save(outlined(contrasted(committed(DRESS / f'{name}.png'), 1.6), earth_dark), name)
    stone, core = kit_tones('sandstone'), kit_tones('laterite')[1]
    for name in SOCKETS:
        height, width = committed(DRESS / f'{name}.png').shape[:2]
        save(socket((width, height), stone, core), name)
    for name in CRACKS:
        save(cracked_brown(committed(DRESS / f'{name}.png')), name)
    print('mended', *INSETS, *SOCKETS, *CRACKS, *RIDE_CORNICES, 'top-cornice')
