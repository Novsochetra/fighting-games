"""The plinth each lion stands on (`dress/plinth.png`): the small one of `sp-terrace-props` at its own
pixels, which are the lions', made long enough for four paws by its own band of dentils and petals,
with a slab over it and a step under it cut anew so nothing on it repeats.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_lions_plinth.py

132 x 32 pixels, 66 x 16 in the world, and like every piece of the dress its own grass and shade at
its foot (sp_dress_kit.grounded). The lion's feet point is its middle, 16 over the floor.
"""
import numpy as np
from PIL import Image

from sp_art import keyed
from sp_dress_kit import grounded, save
from sp_lions_paint import CLEAR, nearest, palette_of

PAINTED = ('sp-terrace-props', (55, 530, 320, 712))
# the columns of the band that come round again, and how many times
BAND, TIMES = (10, 32), 5
SLAB, CARVED = slice(0, 4), slice(4, 25)
STEP_ROWS = 7
TEAL = [(32, 60, 82), (42, 102, 113)]
LICHEN = [(169, 74, 13), (198, 110, 40)]
MOSS = [(59, 78, 37), (104, 112, 45)]
RNG = np.random.default_rng(22)


def small_plinth():
    image = keyed(*PAINTED, leaves=False)
    values = np.asarray(image.crop(image.getbbox())).astype(int)

    return values[..., :3], values[..., 3] > 0


def lengthened(rows):
    start, end = BAND

    return np.concatenate([rows[:, :start], *[rows[:, start:end]] * TIMES, rows[:, end:]], axis=1)


def blocks(width, *, height, tones):
    """A course of worn stone: a lit upper edge, a shaded lower one, joints where no two are as far
    apart, and here and there a chip."""
    light, face, shade, dark = tones
    course = np.zeros((height, width, 3), int)
    course[:] = face
    course[0] = light
    course[-1] = shade
    joint = 0
    while (joint := joint + int(RNG.integers(24, 44))) < width - 12:
        course[1:, joint] = dark
        course[1:-1, joint + 1] = light
        chip = int(RNG.integers(2, 5))
        course[0, joint - chip:joint + 1] = shade

    for _ in range(width * height // 26):
        x, y = int(RNG.integers(2, width - 8)), int(RNG.integers(1, height - 1))
        run = int(RNG.integers(2, 7))
        course[y, x:x + run] = shade if RNG.random() < 0.7 else light
        # wear lies a little lower and further along on the next row, as weather runs off a stone
        if y + 2 < height:
            course[y + 1, x + 1:x + run - 1] = shade

    return course


def grown(index, solid, inks, *, spots, near):
    """Patches of what grows on old stone, each a few pixels of two tones."""
    dark, light = inks
    rows, columns = np.nonzero(solid)
    for x, y, size in spots:
        # a wavering edge rather than a spray: near pixels share their luck two by two
        luck = RNG.random((rows.max() // 2 + 1, columns.max() // 2 + 1))[rows // 2, columns // 2]
        far = np.hypot((columns - x) / 2.2, rows - y) + luck * near
        patch = far < size
        index[rows[patch], columns[patch]] = np.where(RNG.random(patch.sum()) < 0.35, dark, light)


def plinth():
    rgb, solid = small_plinth()
    shape = lengthened(solid)
    long = lengthened(rgb)
    width = long.shape[1]
    # the painter's rim is a hard blue: here it is the lions' own teal
    blue = (long[..., 2] > long[..., 0] + 25) & shape
    long[blue] = np.where(long[blue].sum(1, keepdims=True) > 230, TEAL[1], TEAL[0])
    own = palette_of([(long, shape & ~blue)], 10, [])
    tones = [own[-1], own[-3], own[-4], own[1]]

    carved, carved_shape = long[CARVED], shape[CARVED]
    slab, step = (blocks(width, height=rows, tones=tones) for rows in (4, STEP_ROWS))
    whole = np.concatenate([slab, carved, step])
    whole_shape = np.concatenate([np.ones(slab.shape[:2], bool), carved_shape, np.ones(step.shape[:2], bool)])
    whole[:, -5:][whole_shape[:, -5:]] = TEAL[1]
    whole[:, -2:][whole_shape[:, -2:]] = TEAL[0]

    palette = np.concatenate([own, np.array(TEAL + LICHEN + MOSS, np.uint8)])
    index = np.where(whole_shape, nearest(whole, palette), CLEAR).astype(np.uint8)
    count = len(own) + len(TEAL)
    grown(index, whole_shape, (count, count + 1), spots=[(17, 0, 3), (30, 27, 2.6), (90, 0, 2.4), (62, 20, 2), (112, 5, 2)], near=1.6)
    grown(index, whole_shape, (count + 2, count + 3), spots=[(3, 30, 4), (50, 31, 2.6), (106, 31, 3.6), (121, 13, 2.4), (72, 3, 2), (9, 9, 1.8)], near=1.8)

    return index, palette


def main():
    index, palette = plinth()
    solid = index != CLEAR
    out = np.zeros((*index.shape, 4), np.uint8)
    out[solid, :3] = palette[index[solid]]
    out[solid, 3] = 255
    save(grounded(Image.fromarray(out, 'RGBA'), 'te', 'plinth'), 'plinth')
    print('plinth', index.shape[::-1], len(np.unique(index[solid])), 'colours')


if __name__ == '__main__':
    main()
