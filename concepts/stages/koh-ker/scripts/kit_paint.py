"""Cells a kit paints for itself where no sheet gives what it needs, and the relighting that makes
the faces of one kit the same stones in another light.

The light is from the right: a left face and the joints between stones are slate, a right face
the same stones in the lit ramp. Every random choice comes from a seeded generator, so the export
writes the same atlas each time.
"""
import numpy as np
from scipy import ndimage

from kk_cut import array, picture
from ramps import rgb

BLOCK = 16
SLATE = ['#141a2a', '#1c2333', '#2a3550', '#3d4e6e', '#5a6c8c']


def ramp_of(colours):
    return np.array([rgb(colour) for colour in colours], dtype=float)


def luminance(values):
    return values[..., 0] * 0.3 + values[..., 1] * 0.59 + values[..., 2] * 0.11


def mapped(cell, colours, low=5, high=95, strength=1.0):
    # the cell's own light and shade laid onto a ramp, darkest to lightest, so its stones keep
    # their shapes in another colour
    values = array(cell)
    solid = values[..., 3] > 0
    if not solid.any():
        return cell

    light = luminance(values)
    lo, hi = np.percentile(light[solid], [low, high])
    share = np.clip((light - lo) / max(hi - lo, 1), 0, 1)
    ramp = ramp_of(colours)
    index = np.minimum((share * len(ramp)).astype(int), len(ramp) - 1)
    values[..., :3] += (ramp[index] - values[..., :3]) * strength

    return picture(values)


def faced(cell, side, colours, edge):
    # a wall cell of the run's outer column: its stones in `colours`, its outer column the edge
    values = array(mapped(cell, colours))
    x = 0 if side == 'left' else BLOCK - 1
    values[:, x, :3] = rgb(edge)
    inner = 1 if side == 'left' else BLOCK - 2
    values[:, inner, :3] = values[:, inner, :3] * 0.5 + np.array(rgb(edge)) * 0.5

    return picture(values)


def slate_darks(cell, share=0.18):
    # the darkest part of a cell (the gaps between its stones) turned to slate
    values = array(cell)
    solid = values[..., 3] > 0
    if not solid.any():
        return cell

    light = luminance(values)
    cut = np.percentile(light[solid], share * 100)
    darkest = np.percentile(light[solid], share * 40)
    values[solid & (light <= cut), :3] = rgb('#2a3550')
    values[solid & (light <= darkest), :3] = rgb('#1c2333')

    return picture(values)


def block_cell(face, light, joint, seed, crack=False):
    # one block painted as the top course is: a two-tone dither inside, a lit top edge, a darker
    # foot and left edge, corners rounded a pixel into the joint
    rng = np.random.default_rng(seed)
    face_rgb, light_rgb, joint_rgb = (np.array(rgb(colour), dtype=float) for colour in (face, light, joint))
    dark_rgb = face_rgb * 0.72 + joint_rgb * 0.28
    values = np.zeros((BLOCK, BLOCK, 4))
    values[..., 3] = 255
    values[..., :3] = face_rgb
    ys, xs = np.indices((BLOCK, BLOCK))
    dither = ((xs + ys) % 2 == 0) & (rng.random((BLOCK, BLOCK)) < 0.35)
    values[dither, :3] = face_rgb * 0.88 + light_rgb * 0.12
    values[0, 1:BLOCK - 2, :3] = light_rgb
    values[BLOCK - 2, 1:BLOCK - 1, :3] = dark_rgb
    values[1:BLOCK - 1, 0, :3] = dark_rgb
    values[BLOCK - 1, :, :3] = joint_rgb
    values[:, BLOCK - 1, :3] = joint_rgb
    for y, x in ((0, 0), (0, BLOCK - 2), (BLOCK - 2, 0), (BLOCK - 2, BLOCK - 2)):
        values[y, x, :3] = joint_rgb
    if crack:
        x = int(rng.integers(4, 11))
        for y in range(3, 3 + int(rng.integers(4, 8))):
            values[y, x, :3] = joint_rgb
            x += int(rng.integers(-1, 2))

    return picture(values)


def band_cell(rows, seed):
    # a moulding that runs on: every column the same rows of colour, a little worn
    rng = np.random.default_rng(seed)
    values = np.zeros((BLOCK, BLOCK, 4))
    values[..., 3] = 255
    for y, colour in enumerate(rows):
        values[y, :, :3] = rgb(colour)
    worn = rng.random((BLOCK, BLOCK)) < 0.05
    values[worn, :3] *= 0.85

    return picture(values)


def roots_cell(seed, colours, tuft=False):
    # thin roots hanging from a cell's top: strands 1 or 2 px wide, 6 to 12 long, wandering
    rng = np.random.default_rng(seed)
    values = np.zeros((BLOCK, BLOCK, 4))
    for _ in range(int(rng.integers(2, 4))):
        x, width = int(rng.integers(1, BLOCK - 2)), int(rng.integers(1, 3))
        length = int(rng.integers(6, 13))
        for y in range(length):
            colour = rgb(colours[min(len(colours) - 1, y * len(colours) // length)])
            values[y, x:x + width, :3] = colour
            values[y, x:x + width, 3] = 255
            if rng.random() < 0.3:
                x = int(np.clip(x + rng.integers(-1, 2), 0, BLOCK - width))
    if tuft:
        drooping(values, rng)

    return picture(values)


def drooping(values, rng):
    # a tuft of dry grass hanging over the edge, its blades bending down and to the right
    base = int(rng.integers(3, 9))
    for blade in range(5):
        x, y = base + blade, 0
        for step in range(int(rng.integers(4, 8))):
            values[y, min(BLOCK - 1, x), :3] = rgb('#e8c060' if step < 3 else '#b0622e')
            values[y, min(BLOCK - 1, x), 3] = 255
            y += 1
            x += 1 if step % 2 else 0


def scalloped(cell, seed, radius=4):
    # the cell's foot cut into the round bellies of the cobbles it holds, shaded toward slate
    rng = np.random.default_rng(seed)
    values = array(cell)
    xs = np.arange(BLOCK)
    bottom = np.full(BLOCK, BLOCK - 1, dtype=float)
    left = 0
    while left < BLOCK:
        width = int(rng.integers(radius + 2, 2 * radius + 3))
        middle = left + width / 2
        span = (xs >= left) & (xs < left + width)
        bottom[span] = BLOCK - 4 + 3 * np.sqrt(np.clip(1 - ((xs[span] - middle) / (width / 2)) ** 2, 0, 1))
        left += width
    rows = np.arange(BLOCK)[:, None]
    values[rows > bottom[None, :]] = 0
    shade = np.clip((rows - (BLOCK - 7)) / 6, 0, 1)
    values[..., :3] += (np.array(rgb('#2a3550')) - values[..., :3]) * (shade * 0.6)[..., None]

    return picture(values)


def chipped_cap(top, side, warm=None):
    # the end of a run: its top cell with the outer corner chipped and the outer edge turned down
    # in shade, or lit when `warm` names the light's colour
    values = array(top)
    x = 0 if side == 'left' else BLOCK - 1
    step = 1 if side == 'left' else -1
    for y in range(3):
        values[y, x:x + step * (3 - y):step] = 0 if step > 0 else values[y, x:x + step * (3 - y):step] * 0
    edge = rgb(warm) if warm else rgb('#2a3550')
    for i in range(2 if warm else 1):
        column = x + step * i
        solid = values[:, column, 3] > 0
        values[solid, column, :3] = edge

    return picture(values)


def posterized(cell, colours):
    # a cell softened and laid onto a few flat tones
    values = array(cell)
    solid = values[..., 3] > 0
    light = luminance(values)
    smooth = ndimage.uniform_filter(light, size=3, mode='nearest')
    lo, hi = np.percentile(smooth[solid], [8, 92]) if solid.any() else (0, 255)
    share = np.clip((smooth - lo) / max(hi - lo, 1), 0, 0.999)
    ramp = ramp_of(colours)
    values[..., :3] = ramp[(share * len(ramp)).astype(int)]

    return picture(values)


def toward(cell, colour, share):
    values = array(cell)
    values[..., :3] += (np.array(rgb(colour)) - values[..., :3]) * share

    return picture(values)



def strata_lit(cell, joint, base, light, edge):
    # rock in layers: its darkest third the joints, the rest the base, and where a layer's top
    # meets the joint above it the light, its very top row the edge colour
    values = array(cell)
    solid = values[..., 3] > 0
    light_level = ndimage.uniform_filter(luminance(values), size=2, mode='nearest')
    cut = np.percentile(light_level[solid], 33) if solid.any() else 0
    dark = light_level <= cut
    values[..., :3] = rgb(base)
    values[dark, :3] = rgb(joint)
    above_dark = np.zeros_like(dark)
    above_dark[1:] = dark[:-1]
    values[~dark & above_dark, :3] = rgb(light)
    two_above = np.zeros_like(dark)
    two_above[2:] = dark[:-2]
    values[~dark & above_dark & ~two_above & (np.arange(BLOCK)[:, None] < 6), :3] = rgb(edge)

    return picture(values)


def side_lit(cell, side, ink, warm='#f4b860', slate='#2a3550'):
    # a face or a cap: the cell itself with only its four outer columns changed, lit and leaned
    # warm on the right where the sun is, darkened and leaned to slate on the left, and a pixel
    # of ink down its outer column
    values = array(cell)
    if side == 'right':
        steps = [(12, 0.2), (13, 0.4), (14, 0.7), (15, 1.0)]
        factor, toward_colour = 1.25, np.array(rgb(warm))
    else:
        steps = [(3, 0.2), (2, 0.4), (1, 0.7), (0, 1.0)]
        factor, toward_colour = 0.6, np.array(rgb(slate))
    for x, share in steps:
        column = values[:, x, :3]
        column *= 1 + (factor - 1) * share
        column += (toward_colour - column) * 0.45 * share
    edge = BLOCK - 1 if side == 'right' else 0
    solid = values[:, edge, 3] > 0
    values[solid, edge, :3] = rgb(ink)

    return picture(values)


def nearest_fold(cell, colours):
    # every pixel to its nearest colour of a few: no dither, no posterising of the light
    values = array(cell)
    ramp = ramp_of(colours)
    flat = values[..., :3].reshape(-1, 3)
    index = ((flat[:, None, :] - ramp[None, :, :]) ** 2).sum(axis=2).argmin(axis=1)
    values[..., :3] = ramp[index].reshape(values.shape[0], values.shape[1], 3)

    return picture(values)


def strata_strip(palette, seed, width=128, height=16, thick=(3, 6)):
    # plain rock strata for the deep courses: bands three to five rows thick whose edges wave
    # gently and repeat every `width` columns, a few pixels of the next tone dithered in, now and
    # then a hairline crack along a band
    rng = np.random.default_rng(seed)
    columns = np.arange(width)
    values = np.zeros((height, width, 4))
    values[..., 3] = 255
    edges, y = [], -2
    while y < height:
        y += int(rng.integers(*thick))
        phase, size = rng.random() * 2 * np.pi, rng.random() * 1.5
        edges.append(y + size * np.sin(2 * np.pi * columns / width * int(rng.integers(1, 4)) + phase))
    for row in range(height):
        band = (row > np.array(edges)).sum(axis=0)
        tones = np.array([rgb(palette[(step + seed) % len(palette)]) for step in band], dtype=float)
        dither = (rng.random(width) < 0.12) & ((row + columns) % 2 == 0)
        tones[dither] = tones[dither] * 0.85 + np.array(rgb(palette[0])) * 0.15
        values[row, :, :3] = tones
    crack_row = int(rng.integers(3, height - 3))
    start = int(rng.integers(0, width - 30))
    values[crack_row, start:start + int(rng.integers(12, 30)), :3] = rgb(palette[0])

    return picture(values)
