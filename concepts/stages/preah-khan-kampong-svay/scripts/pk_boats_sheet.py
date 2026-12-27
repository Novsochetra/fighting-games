"""Frames into one sheet, all of one size, and a picture saved with one small palette."""
import numpy as np
from PIL import Image

from pk_boats_lib import BOATS, blank


def boxed(frames, anchor=(0, 0)):
    """The smallest box that holds every frame. Its sides are even and so is its way to the anchor, where the
    deck begins: two picture px are one world px, and an odd one would lie on half a pixel.
    """
    solid = np.any([frame[..., 3] > 0 for frame in frames], axis=0)
    ys, xs = np.nonzero(solid)
    left, top, right, foot = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    left -= (left - anchor[0]) % 2
    top -= (top - anchor[1]) % 2
    right += (right - left) % 2
    foot += (foot - top) % 2

    return int(left), int(top), int(right), int(foot)


def packed(frames, box):
    """One row of frames, as the game reads a strip."""
    left, top, right, foot = box
    width, height = right - left, foot - top
    sheet = blank(width * len(frames), height)
    for i, frame in enumerate(frames):
        part = frame[top:foot, left:right]
        sheet[:part.shape[0], i * width:i * width + part.shape[1]] = part

    return sheet


def indexed(sheet):
    """One palette, clear as entry 0; no half-clear pixel and no pink gets into the game."""
    alpha = sheet[..., 3]
    if set(np.unique(alpha)) - {0, 255}:
        raise SystemExit('a pixel is half clear')

    colours, places = np.unique(sheet[alpha > 0][:, :3], axis=0, return_inverse=True)
    pink = (np.minimum(colours[:, 0].astype(int), colours[:, 2]) - colours[:, 1]) > 40
    if len(colours) > 255 or pink.any():
        raise SystemExit(f'{len(colours)} colours, {pink.sum()} of them pink')

    flat = np.zeros(alpha.shape, np.uint8)
    flat[alpha > 0] = places.reshape(-1) + 1
    out = Image.fromarray(flat, 'P')
    # a palette of more than sixteen is written at eight bits a pixel, which is all the tests' reader takes
    spare = [0, 0, 0] * max(0, 16 - len(colours))
    out.putpalette([0, 0, 0, *colours.reshape(-1).tolist(), *spare])

    return out


def saved(name, sheet, folder=BOATS):
    folder.mkdir(parents=True, exist_ok=True)
    indexed(sheet).save(folder / f'{name}.png', transparency=0, optimize=True)
