"""Lamplight in the houses: dark windows and doors filled with a warm room, its light on the frame
around them, smoke through the thatch, and the small made things along the water."""
import numpy as np

from pd_back_water_kit import joined_spots, picture_of, pixels_of

ROOM = np.array([(104, 58, 32), (158, 88, 38), (208, 128, 50), (240, 178, 82), (252, 224, 150)])
AMBER = np.array((255, 176, 88), float)


def openings(picture, rows, least=(4, 6)):
    """The black boxes between two rows: [left, top, right, bottom], left to right. What is wider
    than a sixth of the picture is the shade under an eave, no window."""
    pixels = pixels_of(picture)
    dark = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < 34)
    dark[:rows[0]] = dark[rows[1]:] = False
    boxes = [(xs.min(), ys.min(), xs.max() + 1, ys.max() + 1) for ys, xs in joined_spots(dark)]

    return sorted(box for box in boxes
                  if least[0] <= box[2] - box[0] <= picture.width / 6
                  and box[3] - box[1] >= least[1])


def room(box, lamp=(0.5, 0.35)):
    """What is seen through a lit window: a plank wall, brightest round its lamp."""
    wide, tall = box[2] - box[0], box[3] - box[1]
    y, x = np.mgrid[0:tall, 0:wide]
    away = np.hypot((x - wide * lamp[0]) / max(wide, 1), (y - tall * lamp[1]) / max(tall, 1) * 1.2)
    light = np.clip(4.4 - away * 4.6 - 0.7 * (x % 4 == 3), 0, 4)

    return ROOM[np.round(light).astype(int)]


def lit(picture, boxes, spill=5, lamp=(0.5, 0.35)):
    """The picture with a lamp in each of `boxes`, and its light on what stands round them."""
    pixels = pixels_of(picture).astype(float)
    rows, columns = pixels.shape[:2]
    y, x = np.mgrid[0:rows, 0:columns]
    for box in boxes:
        across = np.maximum(np.maximum(box[0] - x, x - box[2] + 1), 0)
        down = np.maximum(np.maximum(box[1] - y, (y - box[3] + 1) * 0.7), 0)
        share = np.round(np.clip(1 - np.hypot(across, down) / spill, 0, 1) * 4) / 4 * 0.42
        around = pixels[..., :3] * (1 - share[..., None]) + AMBER * share[..., None]
        pixels[..., :3] = np.where((share > 0)[..., None], np.maximum(around, pixels[..., :3]),
                                   pixels[..., :3])

    for box in boxes:
        inside = pixels[box[1]:box[3], box[0]:box[2]]
        dark = inside[..., :3].max(-1) < 150
        inside[dark, :3] = room(box, lamp)[dark]

    return picture_of(pixels)


def smoke(wide, tall, colour, seed=1, lean=10):
    """A thin column from a kitchen: dense at its foot, wider and fainter as it rises, bent to the
    right by the storm's wind."""
    chance = np.random.default_rng(seed)
    y, x = np.mgrid[0:tall, 0:wide]
    share = 1 - y / tall
    middle = wide * 0.24 + lean * share ** 1.3 + 2 * np.sin(y / 6 + seed)
    grain = np.repeat(np.repeat(chance.normal(0, 0.2, (tall // 2 + 1, wide // 3 + 1)), 2, 0), 3, 1)
    off = np.abs(x - middle) / (2.4 + 8 * share)
    thick = np.clip(1.15 - off + grain[:tall, :wide], 0, 1) * (1 - share) ** 0.55
    out = np.zeros((tall, wide, 4))
    out[..., :3] = colour
    out[..., 3] = np.round(thick * 4) / 4 * 170

    return picture_of(out)


def dugout(across, tones):
    """A moored dugout from the side: a long low hull, both ends turned up, its far wall showing
    dark along the middle."""
    along = np.linspace(-1, 1, across)
    deep = 3 + across // 16
    lift = 2 + across // 14
    rise = np.round(lift * np.abs(along) ** 3.2).astype(int)
    out = np.zeros((lift + deep + 1, across, 4), np.uint8)
    for x in range(across):
        top = lift - rise[x]
        foot = top + max(1, round((lift + deep - top) * (1 - abs(along[x]) ** 7)))
        out[top:foot, x] = (*tones[1], 255)
        out[top, x] = (*tones[3], 255)
        out[top + 1, x] = (*tones[2 if x % 11 else 1], 255)
        out[foot - 1, x] = (*tones[0], 255)

    return picture_of(out)


def jetty(across, tall, tones, seed=1, post=2):
    """A plank walk seen from its side, on posts of uneven height, `post` pixels thick."""
    chance = np.random.default_rng(seed)
    head = 6
    out = np.zeros((tall + head, across, 4), np.uint8)
    x = int(chance.integers(2, 5))
    while x < across - post:
        top = head - int(chance.integers(2, head)) * int(chance.random() < 0.4)
        out[top:, x:x + post] = (*tones[1], 255)
        out[top:, x] = (*tones[2], 255)
        out[top, x:x + post] = (*tones[3], 255)
        out[head + 3:head + 5, x:x + post] = (*tones[0], 255)
        x += int(chance.integers(9, 17)) + post

    out[head] = (*tones[3], 255)
    out[head + 1] = (*tones[2], 255)
    out[head + 2] = (*tones[0], 255)
    joints = np.cumsum(chance.integers(5, 10, across // 5))
    out[head, joints[joints < across]] = (*tones[1], 255)
    out[head:head + 3, [0, -1]] = 0

    return picture_of(out)
