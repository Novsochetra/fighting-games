"""What grows in the Moat and Causeway that is not one of the painted pieces as they are:

    dress/mo-pads.png, mo-lotus-turned.png   the pool's lotus in two other shapes
    dress/mo-bamboo.png       the landing's dry bamboo a step back in the air, so the lookout stands before it
    dress/mo-nest-tree.png    `tree-nests` with two nests, its right limbs broken off, so the tower's door is seen past it
    dress/mo-fern.png         `wall-fern-c` in deep olive, for the last screen, where the hot light bleached the other

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_plants.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_zone_moat_lib import GAME, own_palette, rgb, save, stored

PAD_TONES = ['#8f9654', '#6d7440', '#4c5634', '#1c3f42', '#2c4a3c', '#9ca05c', '#767c44', '#565f38', '#d8c08c', '#f0e6c4']


def pads():
    """two flat pads and a bud not open yet: the lotus's other half, for where the pool already has a flower"""
    out = np.zeros((28, 30, 4))
    dark, stem = '#1c3f42', '#2c4a3c'
    leaf(out, (15, 21), 9, ('#8f9654', '#6d7440', '#4c5634', dark))
    leaf(out, (8, 16), 7, ('#9ca05c', '#767c44', '#565f38', dark))
    for y in range(17, 26):
        out[y, 8 if y < 22 else 9] = (*rgb(stem), 255)

    for y in range(8, 24):
        out[y, 20 + (y < 14)] = (*rgb(stem), 255)

    for y, (left, right) in enumerate([(21, 22), (20, 23), (20, 24), (19, 24), (20, 24), (20, 23)]):
        out[2 + y, left:right] = (*rgb('#d8c08c'), 255)
        out[2 + y, left] = (*rgb('#f0e6c4'), 255)
        out[2 + y, right - 1] = (*rgb('#8f9654'), 255)

    return out


def leaf(out, middle, reach, tones):
    """a pad seen from a little over it: its rim lit on the left, a notch cut to its stem"""
    x, y = middle
    rows = [(-2, 0.62, 0), (-1, 0.9, 1), (0, 1, 1), (1, 0.92, 2), (2, 0.6, 3)]
    for dy, share, step in rows:
        half = round(reach * share)
        for cx in range(max(0, x - half), min(out.shape[1], x + half + 1)):
            side = 0 if cx < x - half * 0.5 and step < 2 else step
            if not (dy < 0 and abs(cx - x - 2) < 1):
                out[y + dy, cx] = (*rgb(tones[side]), 255)


# the turned lotus's own flower, half shut: petals to a point, sunlit on the left, in cool shade on the right, its cup green
FLOWER = [
    '.......w.......',
    '......wwl......',
    '.w....wwl....c.',
    '.ww..wwwlc..cs.',
    '.lww.wwllc.lcs.',
    'w.lwcwwllcslc.s',
    'ww.lcwwllcsl.cs',
    'lwwcwwwlllcscss',
    '.lwwcwwllcslcs.',
    '..lwwcwllslcs..',
    '...llwcllscs...',
    '....glcccsg....',
    '.....gddg......',
    '......dd.......',
    '......dd.......',
]
PETALS = {
    'w': '#fff2d2', 'l': '#f0dcae', 'c': '#d2b684', 's': '#74897c', 'g': '#8f9654', 'd': '#4c5634',
}
# rows over the painted picture, for the petals' tips
FLOWER_OVER = 6


def lotus_turned():
    """the open one the other way round, its light still from the left, with a flower of its own"""
    values = np.asarray(Image.open(GAME / 'dress/mo-lotus.png').convert('RGBA')).astype(np.float64)[:, ::-1].copy()
    solid = values[..., 3] == 255
    xx = np.arange(values.shape[1])[None, :, None]
    lift = np.where(xx < values.shape[1] / 2, 1.1, 0.86)
    values[..., :3] = np.where(solid[..., None], np.clip(values[..., :3] * lift, 0, 255), values[..., :3])

    # the painted flower turned round is lit from the wrong side, and was cut off along the picture's top
    pale = (values[:8, :13, :3].mean(axis=2) > 150) & (values[:8, :13, 3] > 0)
    values[:8, :13][ndimage.binary_dilation(pale)] = 0
    values = np.vstack([np.zeros((FLOWER_OVER, values.shape[1], 4)), values])
    for y, row in enumerate(FLOWER):
        for x, mark in enumerate(row):
            if mark != '.':
                values[y, x] = (*rgb(PETALS[mark]), 255)

    return values


# the limbs of the nest tree that crossed the tower's door: (rows, first column gone)
LIMBS_GONE = [((29, 50), 41), ((50, 55), 42), ((55, 57), 46), ((57, 60), 48), ((68, 77), 47), ((77, 80), 48)]
TORN = [(45, 55), (45, 56), (47, 57), (46, 77), (46, 78)]


def nest_tree():
    values = np.asarray(Image.open(GAME / 'dress/tree-nests.png').convert('RGBA')).astype(np.float64).copy()
    for (top, bottom), left in LIMBS_GONE:
        values[top:bottom, left:] = 0

    # weathered to the grey of old straw and bark: in its own red-brown it was lost on the tower's brick
    solid = values[..., 3] == 255
    grey = values[solid, :3] @ np.array((0.3, 0.59, 0.11))[:, None]
    values[solid, :3] = (grey + (values[solid, :3] - grey) * 0.34) * (1.1, 1.09, 1.0) + (0, 2, 5)
    # the pale wood where they broke
    for x, y in TORN:
        values[y, x] = (*rgb('#c8a47c'), 255)

    return values


OLIVE = ['#2c3a30', '#434e30', '#5c6236', '#7a7a40']


def olive_fern():
    values = np.asarray(Image.open(GAME / 'dress/wall-fern-c.png').convert('RGBA')).astype(np.float64).copy()
    solid = values[..., 3] > 0
    light = values[..., :3].mean(axis=2)
    ranks = np.searchsorted(np.quantile(light[solid], (0.3, 0.6, 0.85)), light)
    values[solid, :3] = np.array([rgb(tone) for tone in OLIVE], float)[ranks[solid]]

    return values


def save_soft(values, name, colours=20):
    """a far piece in a palette of its own, its clear shadow kept as it is"""
    out = Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')
    flat = out.convert('RGB').quantize(colours, dither=Image.Dither.NONE).convert('RGB')
    flat.putalpha(out.getchannel('A'))
    stored(flat, GAME / 'dress' / f'{name}.png')


def bamboo():
    """hazed and cooled, the pinholes in it closed: the white cloud behind it showed through them as specks"""
    values = np.asarray(Image.open(GAME / 'dress/bamboo-clump.png').convert('RGBA')).astype(np.float64)
    solid = values[..., 3] == 255
    pinholes = ndimage.binary_closing(np.pad(solid, 4), np.ones((2, 2)), iterations=2)[4:-4, 4:-4] & ~solid & (values[..., 3] == 0)
    values[pinholes] = (*rgb('#5a5f50'), 255)
    solid |= pinholes
    grey = values[..., :3].mean(axis=2, keepdims=True)
    cooled = (grey + (values[..., :3] - grey) * 0.72) * (0.9, 0.97, 0.98)
    values[solid, :3] = (cooled * 0.72 + np.array(rgb('#9db4b4')) * 0.28)[solid]

    return values


if __name__ == '__main__':
    save_soft(bamboo(), 'mo-bamboo')
    save_soft(lotus_turned(), 'mo-lotus-turned', 32)
    save_soft(nest_tree(), 'mo-nest-tree', 32)
    save_soft(olive_fern(), 'mo-fern')
    save(pads(), 'mo-pads', own_palette(PAD_TONES))
