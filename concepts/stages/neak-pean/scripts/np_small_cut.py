"""What the small things' cutters share: one thing lifted off a painting by its box, put onto the
game's pixels by Pixelize at the size it is seen, and sheets of frames that stand on one foot line."""
import numpy as np
from PIL import Image

import np_art
from np_art import MISSION, cleared, grown, labelled, painting, raw_path, trimmed

REWORK = MISSION / 'chatgpt/rework'
CHATGPT = MISSION / 'chatgpt'


def boxes(path, gap=8, smallest=400):
    """Where the things lie in a painting, in its own pixels, row by row."""
    solid = np.asarray(cleared(Image.open(raw_path(path))))[..., 3] > 0
    labels, count = labelled(grown(solid[::2, ::2], gap // 2))
    found = []
    for label in range(1, count + 1):
        ys, xs = np.nonzero((labels == label) & solid[::2, ::2])
        if len(ys) * 4 >= smallest:
            found.append((int(xs.min()) * 2, int(ys.min()) * 2, int(xs.max()) * 2 + 2, int(ys.max()) * 2 + 2))

    return sorted(found, key=lambda box: (box[1] // 120, box[0]))


def cropped(path, box):
    """The box of a painting as a picture of its own, its file named for what it holds."""
    stem = raw_path(path).stem
    out = np_art.CACHE / f'{stem}-{box[0]}-{box[1]}-{box[2]}-{box[3]}.png'
    np_art.CACHE.mkdir(parents=True, exist_ok=True)
    x0, y0, x1, y1 = box
    whole = Image.open(raw_path(path)).convert('RGB')
    # past the painting's edge lies the key colour, or the crop is filled with black there
    margin = Image.new('RGB', (x1 - x0 + 16, y1 - y0 + 16), (255, 0, 255))
    inside = (max(x0 - 8, 0), max(y0 - 8, 0), min(x1 + 8, whole.width), min(y1 + 8, whole.height))
    margin.paste(whole.crop(inside), (inside[0] - x0 + 8, inside[1] - y0 + 8))
    margin.save(out)

    return out


def lifted_at(path, box, per, colours=24):
    """The thing in `box` at `per` of the painting's pixels to one game pixel, scaled once by Pixelize."""
    width = round((box[2] - box[0] + 16) / per)

    return trimmed(painting(cropped(path, box), width=width, colours=colours))


def lifted(path, box, tall=None, wide=None, colours=24):
    """The thing in `box`, `tall` or `wide` game pixels."""
    per = (box[3] - box[1]) / tall if tall else (box[2] - box[0]) / wide

    return lifted_at(path, box, per, colours)


def on_cells(frames, size, foot):
    """A sheet of frames of one size, each piece centred and its lowest row on `foot`."""
    width, height = size
    sheet = Image.new('RGBA', (width * len(frames), height))
    for i, piece in enumerate(frames):
        sheet.alpha_composite(piece, (i * width + (width - piece.width) // 2, foot + 1 - piece.height))

    return sheet


def centred(frames, anchor='foot'):
    """Every frame on one canvas, centred, on one foot line, one top or about one middle."""
    width, height = max(frame.width for frame in frames), max(frame.height for frame in frames)
    out = []
    for frame in frames:
        canvas = Image.new('RGBA', (width, height))
        free = height - frame.height
        top = {'foot': free, 'top': 0, 'middle': free // 2}[anchor]
        canvas.paste(frame, ((width - frame.width) // 2, top))
        out.append(canvas)

    return out
