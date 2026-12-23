"""One squared block of the wall round the culvert's mouth: a broad lit top, a lit left edge, a face in one tone and a
half, one shade down its right and its foot, and a thin joint."""
import numpy as np

from bm_kit_matter import noise, ramp

# the kit's own stone (`bm-rubble`), joint to highlight
STONES = ramp('#16322b', '#214538', '#30543d', '#3b5e41', '#64754a', '#939255', '#c4b565', '#ecd97f')
JOINT, SHADE, DIM, FACE, WORN, LIT, SHINE = (step / 7 for step in (0, 1, 2, 3, 4, 5, 6))


def rounded(width, height, corner):
    """Which pixels of a block are its own, its corners taken off by so many pixels each."""
    y, x = np.mgrid[0:height, 0:width]
    left, right = x, width - 1 - x
    top, foot = y, height - 1 - y
    top_left, top_right, foot_left, foot_right = corner

    return (left + top >= top_left) & (right + top >= top_right) & (left + foot >= foot_left) & (right + foot >= foot_right)


def block(width, height, seed, lift=0.0):
    """`lift`: how many steps lighter than the rest it lies."""
    y, x = np.mgrid[0:height, 0:width]
    size = (max(width, 16), max(height, 16))
    patch = noise(size, (9, 5), seed)[:height, :width]
    edge = noise((max(width, 16), 16), (5, 16), seed + 1)[0][:width]
    out = np.where(patch > 0.22, WORN, FACE)
    out = np.where(patch < -0.55, DIM, out)

    foot = height - 1 - y
    right = width - 1 - x
    out = np.where((right < 3 + (patch > 0)) & (y > 3), DIM, out)
    out = np.where((foot < 3 + (edge > 0.1)[None]) & (right > 0), DIM, out)
    out = np.where((foot < 2) | (right < 2), SHADE, out)
    out = np.where((x < 3 - (patch < 0)) & (foot > 2), LIT, out)
    out = np.where((y < 4 + (edge > 0.25)[None]) & (right > 1), LIT, out)
    out = np.where((y < 2 + (edge > -0.2)[None]) & (right > 2), SHINE, out)

    random = np.random.default_rng(seed)
    # a chip or two out of the lip, and a crack in the larger ones
    for _ in range(width // 13):
        at = int(random.integers(3, max(4, width - 5)))
        out[1:4, at:at + 2] = DIM

    if width > 22 and height > 12 and random.random() < 0.6:
        column = int(random.integers(width // 3, width - 6))
        for row in range(3, int(height * 0.7)):
            out[row, column], out[row, column + 1] = JOINT, max(out[row, column + 1], WORN)
            column += int(random.integers(-1, 2)) if 4 < column < width - 5 else 0

    solid = rounded(width, height, random.integers(1, 4 if width > 20 else 3, 4))
    held = np.pad(solid, 1)
    held = held[:-2, 1:-1] & held[2:, 1:-1] & held[1:-1, :-2] & held[1:-1, 2:]
    out = np.clip(np.where(held, out + lift / 7, JOINT), 0, 1)

    return np.where(solid, out, np.nan)


def put(light, patch, x, y):
    tall, wide = light.shape
    height, width = patch.shape
    top, left = max(0, y), max(0, x)
    foot, right = min(tall, y + height), min(wide, x + width)
    if top < foot and left < right:
        part = patch[top - y:foot - y, left - x:right - x]
        seen = ~np.isnan(part)
        light[top:foot, left:right][seen] = part[seen]
