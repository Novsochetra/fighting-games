"""Cell touches the C0 review asked of every Bokor kit (build spec, "Changes"): one lit walk line
2 px tall along every top and cap, the same in all eight cells; faces cut from the kit's own fill
with a lit left edge or a teal-shaded right one; fern fronds and roots hanging under the
undersides, two cells of eight left empty; and contrast and colour folds for single cells.
"""
import numpy as np

from bk_cut import array, picture
from ramps import rgb

BLOCK = 16
TEAL = '#16272e'
LEAVES = ['#17302c', '#23463c', '#356052', '#5a7c5c', '#8a9a66']


def lit_line(cell, colours):
    # the same two rows in every cell, so the top reads as one edge across them all
    values = array(cell)
    solid = values[..., 3] > 0
    for x in range(BLOCK):
        rows = np.nonzero(solid[:, x])[0]
        if len(rows):
            for i, colour in enumerate(colours):
                if rows[0] + i < BLOCK:
                    values[rows[0] + i, x, :3] = rgb(colour)

    return picture(values)


def edged(cell, side, colour, width=2, gain=1.0):
    values = array(cell)
    values[..., :3] *= gain
    columns = slice(0, width) if side == 'left' else slice(BLOCK - width, BLOCK)
    values[:, columns, :3] = rgb(colour)

    return picture(values)


def faces(fill, lit, shade=TEAL):
    return [edged(cell, 'left', lit, gain=1.08) for cell in fill[:2]] + [
        edged(cell, 'right', shade, gain=0.72) for cell in fill[2:4]
    ]


def caps(tops, lit, shade=TEAL):
    return [edged(tops[0], 'left', lit), edged(tops[1], 'right', shade, gain=0.85)]


def frond(seed):
    rng = np.random.default_rng(seed)
    values = np.zeros((BLOCK, BLOCK, 4))
    for _ in range(int(rng.integers(2, 4))):
        x, length = int(rng.integers(1, BLOCK - 2)), int(rng.integers(4, 9))
        for y in range(length):
            colour = rgb(LEAVES[min(len(LEAVES) - 1, 1 + y * 3 // length)])
            values[y, x, :3], values[y, x, 3] = colour, 255
            if y % 2 and x + 1 < BLOCK and rng.random() < 0.6:
                values[y, x + 1, :3], values[y, x + 1, 3] = rgb(LEAVES[3]), 255

            x = int(np.clip(x + rng.integers(-1, 2) * (rng.random() < 0.3), 0, BLOCK - 2))

    return picture(values)


def hangs(seed):
    empty = picture(np.zeros((BLOCK, BLOCK, 4)))

    return [frond(seed + i) for i in range(6)] + [empty, empty]


def calmer(cell, contrast=0.5, darkest='#2f4c55', lightest='#97a8a8'):
    values = array(cell)
    solid = values[..., 3] > 0
    if not solid.any():
        return cell

    mean = values[solid, :3].mean(axis=0)
    values[..., :3] = mean + (values[..., :3] - mean) * contrast
    values[..., :3] = np.clip(values[..., :3], np.array(rgb(darkest)), np.array(rgb(lightest)))

    return picture(values)


def grass_family(cell, body='#356052', tips='#8a9a66'):
    values = array(cell)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    leafy = (green > red + 6) & (green >= blue) & (values[..., 3] > 0)
    light = values[..., :3].mean(axis=2)
    values[leafy & (light < 110), :3] = rgb(body)
    values[leafy & (light >= 110), :3] = rgb(tips)

    return picture(values)


def toward(cell, colour, share):
    values = array(cell)
    values[..., :3] += (np.array(rgb(colour)) - values[..., :3]) * share

    return picture(values)


def no_lichen(cell, stone='#56686e'):
    # so the rust lichen under a grass lip marks only a few cells
    values = array(cell)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    rust = (red > green + 30) & (red > blue + 30) & (values[..., 3] > 0)
    values[rust, :3] = rgb(stone)

    return picture(values)


PLASTER = ['#8fa094', '#aebbaa', '#bcc8b6', '#cdd6c4']


def plaster_cell(seed, stain='#8fa094', crack='#6d7f78'):
    rng = np.random.default_rng(seed)
    shades = np.array([rgb(colour) for colour in PLASTER], dtype=float)
    mottle = rng.choice([1, 1, 1, 2, 2, 0], size=(BLOCK, BLOCK))
    values = np.dstack([shades[mottle], np.full((BLOCK, BLOCK), 255.0)])
    if rng.random() < 0.5:
        x = int(rng.integers(2, BLOCK - 3))
        values[int(rng.integers(0, 6)):, x:x + 2, :3] = rgb(stain)

    if rng.random() < 0.4:
        x, y = int(rng.integers(3, BLOCK - 3)), 0
        while y < BLOCK:
            values[y, x, :3] = rgb(crack)
            y, x = y + 1, int(np.clip(x + rng.integers(-1, 2), 0, BLOCK - 1))

    return picture(values)


def corniced(cell, line='#cdd6c4', shade='#8fa094'):
    values = array(cell)
    values[:2, :, :3] = rgb(line)
    values[2, :, :3] = rgb(shade)

    return picture(values)


def flagstone(cell, seed, rows=6):
    rng = np.random.default_rng(seed)
    values = array(cell)
    face = np.array(rgb('#97a8a8'), dtype=float)
    values[:rows, :, :3] = face + rng.integers(-8, 9, (rows, BLOCK, 1))
    values[0, :, :3] = rgb('#bccac6')
    values[rows - 1, :, :3] = rgb('#56686e')
    joint = int(rng.integers(3, BLOCK - 3))
    values[1:rows - 1, joint, :3] = rgb('#56686e')
    values[:rows, :, 3] = 255

    return picture(values)
