"""Roots drawn as what they are, tapering tubes lit from the upper left, along paths of their own: the
frangipani's over the paving it has lifted, the rootlets that hang into the vault under it, and a young fig
in the last wall."""
import numpy as np
from PIL import Image

from pd_kit_matter import noise, ramp
from pd_kit_terrace import MOSS

FRAMES = 4
BARK = ramp('#33271f', '#54432f', '#77623f', '#99805a', '#b9a077', '#d6c29a')


def smooth(points, steps=14):
    """A path through its points with no corner in it."""
    points = np.array([points[0], *points, points[-1]], float)
    out = []
    for i in range(1, len(points) - 2):
        before, start, end, after = points[i - 1:i + 3]
        for part in np.arange(steps) / steps:
            out.append(0.5 * (2 * start + (end - before) * part + (2 * before - 5 * start + 4 * end - after) * part ** 2
                              + (3 * start - before - 3 * end + after) * part ** 3))

    return np.array(out + [points[-1]])


def tube(pixels, path, thick, seed=1, dark=0.0):
    """A root along `path`, `(x, row)` points, from `thick[0]` across to `thick[1]`: each pixel takes the tone
    of how it is turned to the light, with a grain that runs along it; `dark` may be two, for its two ends."""
    line = smooth(path)
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]].astype(float)
    far = np.hypot(columns[..., None] - line[:, 0], rows[..., None] - line[:, 1])
    near = far.argmin(-1)
    share = near / (len(line) - 1)
    reach = (thick[0] + (thick[1] - thick[0]) * share) / 2
    inside = far.min(-1) <= reach + 0.25
    across = (columns - line[near, 0]) * 0.62 + (rows - line[near, 1]) * 0.5
    grain = noise((64, 512), (3, 11), seed)[near % 512, np.round(across * 2).astype(int) % 64]
    start, end = dark if isinstance(dark, tuple) else (dark, dark)
    tones = 2.7 - 2.2 * across / np.maximum(reach, 0.8) + grain * 1.5 - start - (end - start) * share
    steps = np.clip(np.round(tones), 0, len(BARK) - 1).astype(int)
    pixels[inside, :3], pixels[inside, 3] = BARK[steps[inside]], 255


# where the knoll's picture starts in the zone, and its top row on the screen
KNOLL = dict(left=368, top=98, size=(66, 82))
# from the tree's foot at 412: over the slab's edge, down the face and round the crown of the vault under it; a
# finer one the other way; one over the terrace's end, to where the great root hangs
OVER = (
    (((408, 103), (399, 103), (393, 105), (389, 111), (387, 119), (383, 128), (378, 137), (376, 149), (373, 158)), (5, 1.4), 3, (0, 0.8)),
    (((391, 112), (394, 121), (393, 131), (397, 140), (396, 150)), (3, 1.2), 5, 0.5),
    (((384, 126), (388, 134), (387, 143), (390, 152), (388, 161)), (2.6, 1), 6, 0.4),
    (((414, 102), (420, 103), (424, 107), (424, 115), (425, 122), (423, 130)), (5, 3.6), 8, (0, 1.6)),
    (((424, 113), (429, 119), (431, 123), (433, 131)), (2.6, 1.2), 9, (0.3, 1)),
)


def knoll_roots():
    pixels = np.zeros((*KNOLL['size'][::-1], 4), np.uint8)
    for path, thick, seed, dark in OVER:
        tube(pixels, [(x - KNOLL['left'], row - KNOLL['top']) for x, row in path], thick, seed, dark)

    return Image.fromarray(pixels)


def shaded_under(pixels, reach=2, until=None):
    """What lies on a wall throws its shade on it, to its lower right; past column `until` there is no wall."""
    solid = pixels[..., 3] == 255
    cast = np.zeros_like(solid)
    for step in range(1, reach + 1):
        cast[step:, step:] |= solid[:-step, :-step]
    if until:
        cast[:, until:] = False
    pixels[cast & ~solid] = (28, 16, 16, 118)


# the rootlets under the second vault's crown: [across, the row they come out on, how long]
RAIN_OF_ROOTS = ((3, 5, 9), (7, 3, 17), (10, 2, 8), (14, 1, 24), (18, 0, 12), (22, 0, 19), (26, 1, 7), (30, 2, 14), (34, 4, 6))
DARK = ramp('#2c2219', '#4a3a28', '#6b573c', '#8d7650')


def curtain(frame, size=(40, 30)):
    pixels = np.zeros((*size[::-1], 4), np.uint8)
    for i, (x, top, long) in enumerate(RAIN_OF_ROOTS):
        for down in range(long):
            swing = (down / 24) ** 1.5 * 2.2 * np.sin(2 * np.pi * (frame / FRAMES + i / 9))
            column = int(round(x + 0.8 * np.sin(down / 3.4 + x) + swing))
            pixels[top + down, column] = (*DARK[max(2 - down * 3 // long, 0) + (i % 3 == 1)].astype(int), 255)
            if down < long * 0.35 and i % 2:
                pixels[top + down, column + 1] = (*DARK[0].astype(int), 255)

    return Image.fromarray(pixels)


FIG_ROOTS = (
    (((14, 11), (13, 19), (17, 26), (16, 35), (20, 43), (19, 56)), (3.6, 1), 2, (0.6, 1.4)),
    (((13, 18), (9, 23), (8, 30), (5, 35), (6, 46)), (2.4, 0.8), 4, (0.8, 1.6)),
    (((17, 27), (22, 31), (23, 39), (26, 44)), (2, 0.8), 7, (0.9, 1.6)),
    (((8, 29), (11, 36), (10, 47), (12, 53)), (1.6, 0.7), 9, (1, 1.8)),
)
# the fig's leaves: [across, row, how big] of each
FIG_LEAVES = ((5, 3, 3), (11, 2, 4), (18, 3, 4), (24, 5, 3), (8, 7, 4), (15, 7, 4), (21, 9, 3), (3, 9, 2), (12, 12, 3), (18, 13, 2), (6, 13, 2))


def fig(frame):
    """A fig that has seeded itself in a joint high in the last wall: its leaves nod, its roots feel their way
    down the bricks, and a vine hangs from the same crack."""
    pixels = np.zeros((72, 30, 4), np.uint8)
    for path, thick, seed, dark in FIG_ROOTS:
        tube(pixels, path, thick, seed, dark)
    vine(pixels, frame)
    for i, (x, row, big) in enumerate(FIG_LEAVES):
        nod = int(round(np.sin(2 * np.pi * (frame / FRAMES + i / 5))))
        leaf(pixels, x + (nod if big > 2 else 0), row + (nod > 0), big, i)

    return Image.fromarray(pixels)


def leaf(pixels, x, row, big, i):
    """A pointed leaf, its upper left half lit."""
    way = -1 if i % 2 else 1
    for down in range(-big // 2, big // 2 + 1):
        for across in range(-big, big + 1):
            if abs(down) / (big / 2 + 0.4) + abs(across) / (big + 0.4) < 1 and 0 <= x + across < pixels.shape[1] and 0 <= row + down:
                tone = 3.4 - down * 0.8 - across * way * 0.35 - (i % 3) * 0.5
                pixels[row + down, x + across] = (*MOSS[int(np.clip(round(tone), 0, 5))].astype(int), 255)


def vine(pixels, frame, top=12, long=46):
    for down in range(long):
        swing = (down / long) ** 1.5 * 1.8 * np.sin(2 * np.pi * (frame / FRAMES + 0.2))
        x = int(round(25 + 0.9 * np.sin(down / 4) + swing))
        pixels[top + down, x] = (*MOSS[2].astype(int), 255)
        if down % 4 < 2:
            side = 1 if (down // 4) % 2 else -1
            pixels[top + down, x + side] = (*MOSS[4 if side < 0 else 3].astype(int), 255)


def stain(wide=20, tall=70):
    """Rain that has run down the last wall under its top course: a tongue of damp with threads in it, thin at
    both ends. It darkens what it lies on."""
    pixels = np.zeros((tall, wide, 4), np.uint8)
    random = np.random.default_rng(3)
    pixels[..., :3] = (30, 18, 18)
    for x in range(wide):
        long = tall * (0.95 - abs(x - wide * 0.4) / wide * 1.3) + random.uniform(-6, 6)
        for row in range(int(max(long, 0))):
            share = min(row / 9, 1) * (1 - row / long) ** 0.6
            pixels[row, x, 3] = int(round(share * 4) / 4 * 124)

    return Image.fromarray(pixels)


def rooted():
    out = {'knoll-roots': knoll_roots(), 'wall-stain': stain()}
    for frame in range(FRAMES):
        out[f'root-curtain-{frame}'] = curtain(frame)
        out[f'wall-fig-{frame}'] = fig(frame)

    return out
