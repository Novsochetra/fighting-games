"""The hall's four pillars under what is left of their lintel, no two of them alike: one whole, with its lotus; one
the roof's fall has knocked out of line, its lotus split; one snapped off, its head still hanging from the lintel;
and one plain shaft that lost its face. All of them behind who fights, so none has a black line: they are seen
through the gallery's air (bm_scene_pass_bond.py). bm_scene_pass_sets.py saves them.
"""
import numpy as np
from PIL import Image

from bm_scene_pass_bond import aired, aired_picture
from bm_kit_pass_inks import SLATE

SIZE = 224, 112
HEAD, SHAFT, LOTUS, LOW, BASE = (0, 15), (24, 36), (36, 61), (67, 80), (80, 108)
AIR = aired(SLATE)
GONE = 0


def rows(picture, *spans):
    return np.vstack([picture[first:last] for first, last in spans])


def shifted(part, across, wide=40):
    """A part of a pillar pushed aside on a wider sheet."""
    out = np.zeros((len(part), wide, 4), np.uint8)
    left = (wide - part.shape[1]) // 2 + across
    out[:, left:left + part.shape[1]] = part

    return out


def bare(picture, seed):
    """The lotus band as plain stone: the shaft's own rows, their joint at a height of its own."""
    shaft = picture[40 - 18:36].copy()
    shaft = np.vstack([shaft, shaft[::-1]])[:25]
    shaft[seed % 9 + 6] = np.where(shaft[seed % 9 + 6][:, 3:] > 0, [*SLATE[1].astype(int), 255], 0)

    return shaft


def whole(picture):
    return shifted(rows(picture, HEAD, SHAFT, LOTUS, LOW, BASE), 0)


def slipped(picture):
    """Knocked out of line: the lotus stone stands out to one side, split, its corner on the floor."""
    lotus = shifted(rows(picture, LOTUS), 3)
    for row in range(len(lotus)):
        edge = 21 + row // 2 + (row // 3) % 2
        lotus[row, edge:edge + 1, :3] = SLATE[0]
        lotus[row, edge + 1:edge + 2, :3] = np.where(lotus[row, edge + 1:edge + 2, 3:] > 0, SLATE[5], 0)
        if row < 12:
            lotus[row, edge + 2 + row // 2:] = GONE

    head = shifted(rows(picture, HEAD, SHAFT), -1)

    return np.vstack([head, lotus, shifted(rows(picture, LOW), -2), shifted(rows(picture, BASE), 0)])


def snapped_off(picture):
    """Its head hangs from the lintel, its foot stands: between them there is nothing but the room behind."""
    out = shifted(rows(picture, HEAD, SHAFT, LOTUS, LOW, BASE), 0)
    down = np.array([21, 23, 23, 22, 24, 26, 25, 23, 22, 21, 19, 19, 20, 18, 17, 17, 18, 16])
    up = np.array([50, 48, 47, 47, 49, 51, 52, 54, 54, 53, 56, 58, 59, 59, 61, 60, 62, 63])
    for column in range(out.shape[1]):
        step = min(column // 2, len(down) - 1) if column < 36 else -1
        first, last = down[step], up[step]
        out[first:last, column] = GONE
        for row, tone in ((first - 1, SLATE[0]), (last, SLATE[6]), (last + 1, SLATE[5])):
            if out[row, column, 3]:
                out[row, column, :3] = tone

    return out


def stripped(picture):
    """A plain shaft in three stones, a great flake off its edge."""
    out = shifted(np.vstack([rows(picture, HEAD, SHAFT), bare(picture, 4), rows(picture, LOW, BASE)]), 0)
    for row in range(30, 46):
        left = int(np.flatnonzero(out[row, :, 3])[0])
        bite = [1, 2, 3, 4, 4, 5, 5, 4, 5, 4, 3, 3, 2, 2, 1, 1][row - 30]
        out[row, left:left + bite] = GONE
        out[row, left + bite, :3] = SLATE[5]

    return out


def unstained(picture, much):
    """Lichen and moss sunk into the stone, by so much: only one of the four has all of its own."""
    rgb = picture[..., :3].astype(float)
    light = rgb @ (0.3, 0.59, 0.11)
    even = SLATE[np.abs(light[..., None] - SLATE @ (0.3, 0.59, 0.11)).argmin(-1)]
    stained = (rgb[..., 0] > rgb[..., 2] - 14)[..., None]
    out = picture.copy()
    out[..., :3] = np.where(stained, rgb * (1 - much) + even * much, rgb).round()

    return out


# (its look, the picture it is cut from, turned round, where its middle stands, how much of its lichen is gone)
STAND = ((whole, 0, False, 24, 0.35), (slipped, 1, True, 88, 0.8), (snapped_off, 1, False, 158, 0.7), (stripped, 1, True, 204, 0.95))


def roots_off(picture, whole_one):
    """The roots of the painting over one pillar only: elsewhere the rows under the cap are the stone's own."""
    rgb = picture[..., :3].astype(int)
    root = (rgb[..., 0] > rgb[..., 2] + 18) & (np.arange(len(picture))[:, None] < 26)
    if whole_one:
        return picture

    out = picture.copy()
    for row, column in zip(*np.nonzero(root)):
        good = np.flatnonzero(~root[row] & (picture[row, :, 3] > 0))
        out[row, column] = picture[row, good[np.abs(good - column).argmin()]] if len(good) else picture[row, column]

    return out


def arcade(pillar, lintel):
    """`pillar(which)` cuts one out of the painting, `lintel` is their beam with its foot: 24 rows of it."""
    out = Image.new('RGBA', SIZE)
    out.alpha_composite(lintel, (0, 0))
    for look, which, turned, middle, much in STAND:
        picture = np.asarray(pillar(which))
        picture = picture[:, ::-1] if turned else picture
        picture = unstained(roots_off(picture, look is whole), much)
        out.alpha_composite(Image.fromarray(look(picture)), (middle - 20, 18))

    return Image.fromarray(aired_picture(np.asarray(out), 1.1))
