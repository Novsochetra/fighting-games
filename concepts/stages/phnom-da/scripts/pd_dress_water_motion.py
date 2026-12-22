"""How a piece of pd_dress_water.py stands and moves: its contact shadow, frames on one foot line,
plants that bend, things that swing."""
import numpy as np
from PIL import Image


def shadowed(picture, tint=(22, 26, 24), spread=2):
    """A soft contact shadow under what stands: one row beside the feet and two under them, so the
    piece is laid with `sink: 2` and its own lowest row is the last one above the ground."""
    pixels = np.asarray(picture)
    feet = np.nonzero((pixels[-3:, :, 3] > 0).any(0))[0]
    left, right = feet.min(), feet.max() + 1
    width = picture.width + 2 * spread
    out = np.zeros((picture.height + 2, width, 4), np.uint8)
    for row, grow, alpha in ((-3, 1, 74), (-2, 2, 112), (-1, 0, 62)):
        out[row, max(left + spread - grow, 0):right + spread + grow] = (*tint, alpha)
    out[-2, left + spread - 2, 3] = 60

    shade = Image.fromarray(out)
    shade.alpha_composite(picture, (spread, 0))

    return shade


def same_size(frames, anchor='foot'):
    """Every frame on one canvas, centred, standing on one foot line, hanging from one top or, for
    what leaps, about one middle (`anchor`)."""
    width, height = max(frame.width for frame in frames), max(frame.height for frame in frames)
    out = []
    for frame in frames:
        canvas = Image.new('RGBA', (width, height))
        free = height - frame.height
        top = {'foot': free, 'top': 0, 'middle': free // 2}[anchor]
        canvas.alpha_composite(frame, ((width - frame.width) // 2, top))
        out.append(canvas)

    return out


def leaned(picture, reach, rooted=0.35):
    """Bends a plant with the wind: rows above `rooted` of its height go sideways by up to `reach`."""
    pixels = np.asarray(picture)
    height = pixels.shape[0]
    side = int(np.ceil(abs(reach)))
    out = np.zeros((height, pixels.shape[1] + 2 * side, 4), np.uint8)
    for row in range(height):
        high = max(0, (1 - row / height - rooted) / (1 - rooted))
        shift = side + round(reach * high ** 1.4)
        out[row, shift:shift + pixels.shape[1]] = pixels[row]

    return Image.fromarray(out)


def swung(picture, reach=2, beats=8, still=0.0, box=None):
    """Something hanging that swings from its top: each row goes sideways by its share of `reach`.
    `box` swings only a part of the picture (a gong's log in its frame), the rest standing still."""
    left, top, right, bottom = box or (0, 0, picture.width, picture.height)
    part = np.asarray(picture)[top:bottom, left:right]
    side = 0 if box else reach
    frames = []
    for beat in range(beats):
        way = np.sin(beat * 2 * np.pi / beats) * reach
        canvas = np.zeros((picture.height, picture.width + 2 * side, 4), np.uint8)
        canvas[:, side:side + picture.width] = np.asarray(picture)
        canvas[top:bottom, left + side:right + side] = 0
        for row in range(bottom - top):
            share = max(0, row / (bottom - top) - still) / (1 - still)
            shift = left + side + round(way * share)
            line = canvas[top + row, shift:shift + right - left]
            solid = part[row][:line.shape[0], 3] > 0
            line[solid] = part[row][:line.shape[0]][solid]
        frames.append(Image.fromarray(canvas))

    return frames
