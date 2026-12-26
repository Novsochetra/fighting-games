"""How a dressing piece moves: frames on one canvas, flames that flicker, a part that dips."""
import numpy as np
from PIL import Image

FIRE = {'o': (232, 114, 34), 'y': (252, 188, 68), 'w': (255, 244, 188)}


def same_size(frames, anchor='foot'):
    """Every frame on one canvas, centred, on one foot line (or one top, or about one middle)."""
    width, height = max(frame.width for frame in frames), max(frame.height for frame in frames)
    out = []
    for frame in frames:
        canvas = Image.new('RGBA', (width, height))
        free = height - frame.height
        top = {'foot': free, 'top': 0, 'middle': free // 2}[anchor]
        canvas.paste(frame, ((width - frame.width) // 2, top))
        out.append(canvas)

    return out


def is_fire(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (red > 196) & (green > 90) & (red - blue > 70) & (pixels[..., 3] > 0)


def tips(picture):
    """(x, row) of the top of every painted flame: the highest pixel of each run of fire."""
    fire = is_fire(np.asarray(picture))
    columns = np.nonzero(fire.any(0))[0]
    if not len(columns):
        return []

    spots = []
    for group in np.split(columns, np.nonzero(np.diff(columns) > 1)[0] + 1):
        tops = [(int(np.nonzero(fire[:, column])[0][0]), int(column)) for column in group]
        row, column = min(tops)
        spots.append((column, row))

    return spots


def flickering(picture, room=2):
    """Four frames of the flames as painted: each one's tip rises, falls and leans on a beat of its
    own, and nothing else moves."""
    base = np.zeros((picture.height + room, picture.width, 4), np.uint8)
    base[room:] = np.asarray(picture)

    spots = tips(Image.fromarray(base))
    frames = []
    for beat in range(4):
        pixels = base.copy()
        for i, (x, row) in enumerate(spots):
            way = (beat + i * 3) % 4
            if way == 1:
                pixels[row, x] = 0
            elif way > 1:
                pixels[row - 1, x] = (*FIRE['y'], 255)
                pixels[row - 2, min(x + way - 2, pixels.shape[1] - 1)] = (*FIRE['o'], 255)

        frames.append(Image.fromarray(pixels))

    return frames


def nudged(picture, box, down=0, right=0):
    """A part of an animal moved a pixel: a head that dips, a tail that flicks."""
    left, top, far, low = box
    pixels = np.asarray(picture).copy()
    part = pixels[top:low, left:far].copy()
    pixels[top:low, left:far] = 0
    for row, column in zip(*np.nonzero(part[..., 3])):
        y, x = top + row + down, left + column + right
        if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1]:
            pixels[y, x] = part[row, column]

    return Image.fromarray(pixels)
