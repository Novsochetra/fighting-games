"""Where the day comes into the Cave: the crack over the sump and the light that falls through it and
through the great chamber's hole (added onto the picture), and the clear rain that comes in by them."""
import numpy as np
from PIL import Image

from pd_art import home, labelled
from pd_fx_tools import glow, wavy
from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_kit_matter import cells, noise, paint, ramp, shaded
from pd_zone_cave_masses import stones, turned
from pd_zone_cave_rock import STONES

LIT = ramp('#24263a', '#2f3549', '#404a5f', '#566377', '#6f7f8b', '#8c9ca3', '#abbabb')
SKY = ramp('#a9b9bd', '#bccacb', '#cfdad8', '#dfe7e2', '#eef2e9')
ROOT = ramp('#2a2320', '#4c4035', '#7a6a55', '#a8987c')
COLD = (190, 210, 214)


def far_from(size, holes, seed, by):
    """How far each pixel is from the ragged edge of a hole made of ellipses (x, y, half, tall): under
    0 is inside it."""
    y, x = np.mgrid[0:size[1], 0:size[0]]
    broken = noise(size, (11, 9), seed) * by + noise(size, (4, 4), seed + 1) * by * 0.45
    away = [(np.hypot((x - cx) / half, (y - cy) / tall) - 1) * min(half, tall) for cx, cy, half, tall in holes]

    return np.min(away, axis=0) + broken


def biggest(solid):
    """The wall in one piece, without the stones that came loose from it."""
    labels, _ = labelled(solid)
    sizes = np.bincount(labels.ravel())
    sizes[0] = 0

    return labels == sizes.argmax()


def hole(size, holes, seed, reach, spread, by=2.4):
    """A wall of dark stone with a hole in it onto a pale sky. The stone is lit round the hole, most
    of all under it and to its right, and goes out in ragged stones where the light does."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width]
    away = far_from(size, holes, seed, by)
    cx, cy = np.mean([each[:2] for each in holes], axis=0)
    light = np.clip(1 - away / reach, 0, 1) ** 1.5
    side = 0.62 + 0.38 * np.clip((x - cx) / reach * 0.5 + (y - cy) / reach * 1.6, -1, 1)
    field = cells(size, (17, 9), seed + 4, sizes=0.5, warp=2.4)
    stone = shaded(field, STONES) * 0.8 - 0.7 + light * side * 4.8
    rim = (away < 2.2) & (away >= 0)
    stone[rim] += np.where(y > cy, 1.4, -2.6)[rim]
    pixels = paint(np.clip(stone, 0, 6), LIT).astype(float)

    # its top courses are the hill's own brown rock, as the shaft is that comes down after them
    high = np.bincount(field['stone'].ravel(), y.ravel()) / np.maximum(np.bincount(field['stone'].ravel()), 1)
    brown = high[field['stone']] < 15
    pixels[brown] = paint(np.clip(stone - 0.3, 0, 6), ROCK).astype(float)[brown]

    cloud = noise(size, (26, 7), seed + 8) * 1.3 + (y - cy) / 24 + 0.6
    sky = paint(np.clip(cloud, 0, 4), SKY).astype(float)
    pixels[away < 0] = sky[away < 0]

    keep = away.max() if spread is None else spread
    nearest = np.bincount(field['stone'].ravel(), away.ravel()) / np.maximum(np.bincount(field['stone'].ravel()), 1)
    whole = nearest + np.random.default_rng(seed).normal(0, 7, len(nearest)) < keep
    pixels[..., 3] = np.where(biggest(whole[field['stone']] | (away < 3)), 255, 0)

    return pixels, away


def rootlets(pixels, away, starts, seed):
    """Roots from the hole's upper lip, dark against the day, paler where they hang under it."""
    random = np.random.default_rng(seed)
    height, width = away.shape
    for x, long, thick in starts:
        rows = np.flatnonzero(away[:, x] < 0)
        if not len(rows):
            continue

        at, row = float(x), max(rows[0] - 3, 0)
        for step in range(long):
            at += random.uniform(-0.62, 0.62)
            wide = thick if step < long * 0.55 else 1
            y = row + step
            for column in range(int(at), int(at) + wide):
                if y < height and 0 <= column < width:
                    tone = 1 if away[y, column] < 0 else 2
                    pixels[y, column] = (*ROOT[tone - (column == int(at) + wide - 1 and wide > 1)], 255)

    return pixels


def greens(pixels, spots):
    """Creepers and ferns of the hill let down over the rim: (dress piece, left, top)."""
    scene = picture_of(pixels)
    for name, x, y in spots:
        scene.alpha_composite(Image.open(home(f'dress/{name}.png')).convert('RGBA'), (x, y))

    return scene


def capped(pixels, away):
    """The roof between the zone's blocks either side of it, its own stones, ragged under, split by the crack."""
    left, right = CAP
    size = (right - left, 30)
    under = np.round(17 + noise((size[0], 8), (6, 8), 87)[0] * 4 - np.abs(np.arange(size[0]) - 20) * 0.25)
    solid = (np.arange(30)[:, None] < under[None]) & (away[:30, left:right] > 0.4)
    rock = turned(stones(CRACK_AT - 62 + left, 0, size), solid, 0.8)
    pixels[:30, left:right][solid] = rock[solid]

    return pixels


# the crack's middle in the zone, and the columns of its picture the roof is open over
CRACK_AT, CAP = 244, (42, 84)


def crack():
    size = (124, 136)
    pixels, away = hole(size, [(60, 1, 2.6, 9), (61, 20, 4.5, 15), (64, 36, 3, 9), (67, 50, 2, 8)], 81, 25, 17, 1.7)
    pixels = capped(pixels, away)
    # what it lights of the wall goes out softly, down and to both sides: no stone of it ends in an edge
    y, x = np.mgrid[0:size[1], 0:size[0]]
    held = np.clip(1 - np.maximum(np.hypot((x - 63) / 30, np.maximum(y - 30, 0) / 44) - 0.35, 0) / 0.62, 0, 1)
    pixels[..., 3] *= np.where(y > 17, np.round(held * 8) / 8, 1)
    pixels = rootlets(pixels, away, [(59, 34, 1), (66, 24, 1)], 5)

    return greens(pixels, [('cut-creeper-0-0', 50, 8)])


def ray(size, lean, widths, seed, strength=0.5, foot=0.75):
    """A shaft of pale light: `lean` columns a row, `widths` at its top and its foot, uneven across as
    the hole lets it through."""
    height, width = size
    y, x = np.mgrid[0:height, 0:width]
    down = y / (height - 1)
    wide = widths[0] + (widths[1] - widths[0]) * down
    left = 4 + lean * y - wide * 0.12 * down
    across = (x - left) / wide
    edge = np.clip(np.minimum(across, 1 - across) / 0.26, 0, 1)
    line = 0.62 + 0.38 * np.clip(0.5 + wavy((1, 256), 26, 1, seed)[0] * 0.9, 0, 1)
    share = edge * edge * (3 - 2 * edge) * np.interp(np.clip(across, 0, 1) * 255, np.arange(256), line)
    share *= np.clip(down * 9, 0, 1) * (1 - foot * down) * np.clip((1 - down) * 7, 0, 1)

    return glow(share, COLD, strength)
