"""One cell of a raider's sheet: pieces turned and set down on it at the sheet's own pixel size, and
the figure on it moved, shaded and cleaned.

A pose sets the painting's point `pivot` on the cell's point `at`, turned by `turn` degrees (forward is
positive), so the pieces of one painting fall back into place when they all share a pose.
"""
import math

import numpy as np
from PIL import Image

from sp_raiders_painting import ART

FINE = 6


def blank(size):
    return np.zeros((size[1], size[0], 4))


def lay(cell, layer):
    solid = layer[..., 3] > 127
    cell[solid] = layer[solid]


def stamp(cell, small, at):
    """a small drawing laid on the cell round the point `at`"""
    height, width = small.shape[:2]
    left, top = round(float(at[0])) - width // 2, round(float(at[1])) - height // 2
    for y in range(max(0, -top), min(height, cell.shape[0] - top)):
        for x in range(max(0, -left), min(width, cell.shape[1] - left)):
            if small[y, x, 3] > 0:
                cell[top + y, left + x] = small[y, x]


def moved(cell, size, by):
    """a cell laid on a bigger or taller one, `by` across and down"""
    out = Image.new('RGBA', size)
    out.paste(Image.fromarray(cell.round().astype(np.uint8)), by)

    return np.array(out).astype(float)


def ground(cell, line):
    """the figure moved up or down so its lowest painted row is `line`"""
    rows = np.nonzero(cell[..., 3].any(axis=1))[0]

    return np.roll(cell, line - rows[-1], axis=0)


def turned(angle):
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))

    return np.array([[c, -s], [s, c]])


def draw(art, size, pose):
    """one piece at the sheet's pixel size: every sheet pixel is the mean of what it covers, whole or
    nothing at its edge. `lean` slides the piece sideways by that much per pixel over the pivot"""
    width, height = size
    grid = (np.arange(width * FINE) + 0.5) / FINE, (np.arange(height * FINE) + 0.5) / FINE
    xs, ys = np.meshgrid(*grid)
    dx, dy = xs - pose['at'][0], ys - pose['at'][1]
    dx = dx + pose.get('lean', 0) * dy

    back = np.linalg.inv(turned(pose.get('turn', 0)))
    stretch = pose.get('stretch', (1, 1))
    per = pose['per'] / pose.get('scale', 1) / ART
    u = (back[0, 0] * dx + back[0, 1] * dy) * per * pose.get('flip', 1) / stretch[0] + pose['pivot'][0] / ART
    v = (back[1, 0] * dx + back[1, 1] * dy) * per / stretch[1] + pose['pivot'][1] / ART
    iu, iv = np.floor(u).astype(int), np.floor(v).astype(int)
    within = (iu >= 0) & (iv >= 0) & (iu < art.shape[1]) & (iv < art.shape[0])

    sample = np.zeros((*u.shape, 4))
    sample[within] = art[iv[within], iu[within]]
    solid = sample[..., 3:] / 255
    fold = (height, FINE, width, FINE)
    cover = solid[..., 0].reshape(fold).mean(axis=(1, 3))

    colour = (sample[..., :3] * solid).reshape(*fold, 3).sum(axis=(1, 3))
    weight = np.maximum(solid[..., 0].reshape(fold).sum(axis=(1, 3)), 1e-6)
    out = np.zeros((height, width, 4))
    out[..., :3] = colour / weight[..., None]
    out[..., 3] = np.where(cover >= pose.get('edge', 0.5), 255, 0)

    return out


def turned_whole(art, turn):
    """a small drawing turned with every pixel kept whole"""
    size = 17
    ys, xs = np.mgrid[0:size, 0:size] - size // 2
    back = np.linalg.inv(turned(turn))
    middle = (art.shape[1] - 1) / 2, (art.shape[0] - 1) / 2

    u = np.round(back[0, 0] * xs + back[0, 1] * ys + middle[0]).astype(int)
    v = np.round(back[1, 0] * xs + back[1, 1] * ys + middle[1]).astype(int)

    within = (u >= 0) & (v >= 0) & (u < art.shape[1]) & (v < art.shape[0])
    out = np.zeros((size, size, 4))
    out[within] = art[v[within], u[within]]

    return out


def shaded(art, by, tint=(1, 1, 1)):
    out = art.copy()
    for i in range(3):
        out[..., i] = np.clip(out[..., i] * by * tint[i], 0, 255)

    return out


def lightness(art):
    return (0.3 * art[..., 0] + 0.59 * art[..., 1] + 0.11 * art[..., 2]) / 255


def check_cloth(layer, at):
    """the red krama's checks, too fine to come through the cut and blurred pink by it, woven back in"""
    r, g, b, a = (layer[..., i] for i in range(4))
    ys, xs = np.mgrid[0:layer.shape[0], 0:layer.shape[1]]
    column, row = xs - round(float(at[0])), ys - round(float(at[1]))
    cloth = (a > 0) & (r > 118) & (g < r * 0.74) & (b > g * 0.74)
    light = np.clip(lightness(layer) * 2.3, 0.45, 1)[..., None]
    woven = cloth & ((column + row) % 2 == 0) & (row % 2 == 0)
    layer[..., :3] = np.where(cloth[..., None], np.array((222, 48, 36)) * light, layer[..., :3])
    layer[woven, :3] = np.array((250, 206, 184)) * (0.35 + 0.65 * light[woven])

    return layer


def biggest(cell):
    """the figure without the specks that came loose from it"""
    solid = cell[..., 3] > 0
    label = np.zeros(solid.shape, int)
    sizes = [0]
    for start in zip(*np.nonzero(solid)):
        if label[start]:
            continue

        mark, stack = len(sizes), [start]
        label[start] = mark
        sizes.append(0)
        while stack:
            y, x = stack.pop()
            sizes[mark] += 1
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < solid.shape[0] and 0 <= nx < solid.shape[1] and solid[ny, nx] and not label[ny, nx]:
                    label[ny, nx] = mark
                    stack.append((ny, nx))

    cell[label != int(np.argmax(sizes))] = 0

    return cell
