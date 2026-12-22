"""What people have set in the old canal, drawn on the game's own pixels: bamboo, nets, and the
fishers' lift net with its stone (the weir and the hyacinth have files of their own). Light comes
from the left."""
import numpy as np
from PIL import Image

from pd_back_water_kit import picture_of


def drawn(width, height):
    return np.zeros((height, width, 4), np.uint8)


def curve(points, samples=160):
    """A line bent through `points`, one spot for every pixel it crosses."""
    spots = np.array(points, float)
    along = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(spots, axis=0).T))])
    steps = np.linspace(0, along[-1], max(samples, int(along[-1] * 2)))
    rounded = [bent(along, spots[:, axis], steps) for axis in (0, 1)]
    path = np.stack(rounded, 1).round().astype(int)

    return path[np.concatenate([[True], (np.diff(path, axis=0) != 0).any(1)])]


def bent(along, values, steps):
    """Through three points or more as one smooth bow, straight through two."""
    if len(along) < 3:
        return np.interp(steps, along, values)

    return np.polyval(np.polyfit(along, values, min(len(along) - 1, 3)), steps)


def cane(pixels, points, tones, thick=2, knot=11):
    """A bamboo along `points`: lit along its upper side, dark under it, a knot every `knot`."""
    path = curve(points)
    upright = abs(points[-1][1] - points[0][1]) > abs(points[-1][0] - points[0][0])
    for step, (x, y) in enumerate(path):
        tone = [tones[0], *[tones[1]] * max(thick - 2, 0), tones[3]][::-1][:thick]
        for across in range(thick):
            colour = tone[across] if step % knot else tones[2 if across == 0 else 0]
            column, row = (x + across, y) if upright else (x, y + across)
            if 0 <= row < pixels.shape[0] and 0 <= column < pixels.shape[1]:
                pixels[row, column] = (*colour, 255)

    return pixels


def net_between(pixels, left, right, sags, colour, drops=(), slip=0):
    """A net hung between two corners: a fine mesh seen against the light, thick where it gathers
    along its foot, water running off it at `drops`, `slip` rows on its way."""
    (x0, y0), (x1, y1) = left, right
    for x in range(x0, x1 + 1):
        share = (x - x0) / (x1 - x0)
        rim = y0 + (y1 - y0) * share
        bow = 1 - (2 * share - 1) ** 2
        top, foot = (round(rim + sag * bow) for sag in sags)
        for y in range(top, foot + 1):
            knots = (x + y) % 4 == 0 or (x - y) % 4 == 0
            deep = (y - top) / max(foot - top, 1)
            alpha = 190 if y in (top, foot) else 150 if knots else 26 + 54 * deep
            if pixels[y, x, 3] == 0:
                pixels[y, x] = (*colour, round(alpha))

    for x, fall in drops:
        share = (x - x0) / (x1 - x0)
        foot = round(y0 + (y1 - y0) * share + sags[1] * (1 - (2 * share - 1) ** 2))
        for y in range(foot + 1 + (slip + x) % 6, min(foot + fall, pixels.shape[0]), 6):
            pixels[y:y + 2, x] = (*colour, 190)

    return pixels


# the columns of its own picture the net's two legs stand in the water at
NET_FEET = (16, 42)


def lift_net(tones, cord, size=(98, 61), dip=0, sway=0, slip=0):
    """The net let down over the canal on a long lever: two crossed legs in the water, the lever over
    them, two arms slanting down from its end like the ridges of a tent, and the net slack between
    their tips. The lever's short end carries a stone. `dip` lets the net down, `sway` is how far the
    wind has it."""
    pixels = drawn(*size)
    left, right = (41 + sway, 34 + dip), (92 + sway, 31 + dip)
    net_between(pixels, left, right, (5, 19), cord, [(56, 14), (68, 20), (79, 16)], slip)
    foot = size[1] - 1
    dim = [tones[0], tones[0], tones[1], tones[2]]
    cane(pixels, [(NET_FEET[0], foot), (28, 27)], tones, 3)
    cane(pixels, [(NET_FEET[1], foot), (31, 27)], dim, 3)
    fork, head = (30, 32), (66, 4 + dip)
    cane(pixels, [(14, 40 - dip // 2), fork, head], tones, 3)
    for x, y in (left, right):
        cane(pixels, [head, ((head[0] + x) / 2 + (x - head[0]) * 0.02, (head[1] + y) / 2 - 1), (x, y)], tones, 2, 9)

    lash(pixels, (28, 30), (7, 5), tones, cord)
    lash(pixels, (head[0] - 2, head[1] - 1), (5, 5), tones, cord)
    counterweight(pixels, (10, 41 - dip // 2), tones, cord)
    legs = pixels[-2:]
    legs[..., :3] = np.where(legs[..., 3:] == 255, legs[..., :3] * 0.56, legs[..., :3])

    return picture_of(pixels)


NET_SWAY = [0, 1, 1, 2, 2, 1, 1, 0, 0, -1, -1, 0]


def lift_net_strip(tones, cord):
    """The net as it swings in the wind and drips, frame beside frame."""
    frames = [lift_net(tones, cord, dip=int(sway > 0), sway=sway, slip=i * 2)
              for i, sway in enumerate(NET_SWAY)]
    strip = Image.new('RGBA', (frames[0].width * len(frames), frames[0].height))
    for i, frame in enumerate(frames):
        strip.paste(frame, (i * frame.width, 0))

    return strip


def lash(pixels, corner, size, tones, cord):
    x, y = corner
    for row in range(size[1]):
        pixels[y + row, x:x + size[0]] = (*(cord if row % 2 else tones[0]), 255)


# the stone hangs low on a long cord, clear of the lit windows of the bank behind it
DROP = 6


def counterweight(pixels, corner, tones, cord):
    x, y = corner
    pixels[y:y + DROP, x + 5] = (*cord, 255)
    rows = [(2, 9), (1, 10), (0, 11), (0, 11), (0, 11), (1, 10), (2, 9)]
    for row, (left, right) in enumerate(rows):
        pixels[y + DROP + row, x + left:x + right] = (*tones[1], 255)
        pixels[y + DROP + row, x + left:x + left + 3] = (*tones[2], 255)
        pixels[y + DROP + row, x + right - 2:x + right] = (*tones[0], 255)
