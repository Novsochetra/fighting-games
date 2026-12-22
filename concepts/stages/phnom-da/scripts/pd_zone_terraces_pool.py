"""Standing water of the Brick Terraces' own: the rain the settled court holds before the blind door, and what
the flood carries past the vaults, a lotus with its pads and two coconuts."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_kit_matter import ramp

FRAMES = 8
# the pool lies in the court's dip from side to side, a row under its brink
POOL = dict(left=616, top=134, size=(80, 10), line=3)
WET = ramp('#4b5049', '#69695a', '#8b836a', '#b0a37e', '#d2c096', '#f2e4b8')
GOLD = np.array((255, 222, 150), float)
PETALS = ((255, 250, 232), (240, 180, 70), (214, 200, 168))
FLOWERS = ((22, 0), (37, 3), (63, 5))
RINGS = ((12, 0), (30, 3), (47, 6), (56, 2), (70, 5))
# where the shaft of sun falls into it: the middle of it, how far either way, and what it lights
SUN = dict(at=39, half=15, glow=(0.75, 0.5, 0.25))


def pool(frame):
    """Seen flat from the side, as all of the road is: a low wall of clear water against the riser, brightest under its
    skin and brown at its bed, with the upright streaks of what runs down the stone behind it."""
    wide, tall = POOL['size']
    line = POOL['line']
    rows, columns = np.mgrid[0:tall, 0:wide].astype(float)
    turn = 2 * np.pi * frame / FRAMES
    streaks = np.sin(columns * 0.83 + 1.7 * np.sin(columns * 0.21)) + 0.5 * np.sin(columns * 1.9 + 1)
    lit = 0.45 * np.sin(columns * 0.16 + turn)
    tones = 2.6 - (rows - line) * 0.36 + (streaks > 0.75) * 0.8 - (streaks < -0.95) * 0.8 + lit * 0.6
    colours = WET[np.clip(np.round(tones), 0, 5).astype(int)].astype(float)
    away = np.abs(columns - SUN['at'] + (rows - line) * 0.7) / SUN['half']
    sun = np.select([away < 0.45, away < 0.75, away < 1.0], SUN['glow'], 0) * np.where(streaks > -0.4, 1, 0.5)
    colours += (GOLD - colours) * (sun * (1 - (rows - line) * 0.07))[..., None]
    pixels = np.dstack([colours, np.full(rows.shape, 238.0)])
    pixels[:line, :, 3] = 0
    surface(pixels, frame, line, wide)

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8))


def surface(pixels, frame, line, wide):
    """Its top row, bright in lengths; the rings the last drops leave on it, each open and gone; three flowers
    off the tree, that ride it."""
    turn = 2 * np.pi * frame / FRAMES
    for x in range(wide):
        bright = np.sin(x * 0.24 + turn) + 0.5 * np.sin(x * 0.71 - turn * 2)
        pixels[line, x, :3] = WET[5 if bright > 0.55 else 4 if bright > -0.5 else 3]
    for x, start in RINGS:
        age = (frame - start) % FRAMES
        if age == 0:
            pixels[line - 2:line, x] = (*WET[5], 255)
        elif age < 4:
            for side in (-1, 1):
                pixels[line, x + side * age * 2, :3] = (246, 240, 214)
                pixels[line + 1, x + side * age * 2, :3] = WET[1]
    for x, start in FLOWERS:
        row = line - (np.sin(turn + start) > 0.2)
        for aside, tone in ((-2, 2), (-1, 0), (0, 1), (1, 0), (2, 0)):
            pixels[row, x + aside] = (*PETALS[tone], 255)
        for aside in (-1, 0, 1):
            pixels[row - 1, x + aside] = (*PETALS[0 if aside < 1 else 2], 255)


DRESS = BACKDROPS / 'dress'
OLIVE, UMBER = ((58, 66, 38), (92, 104, 52)), ((88, 66, 46), (122, 96, 66))
PADS = ramp('#3d4a2a', '#56683a', '#75874a', '#97a55e', '#b7bd7c')


def softened(picture, inks):
    """Its near-black outline taken to a dark of its own colour, on the side to the light a paler one."""
    pixels = np.asarray(picture).astype(float).copy()
    dark = (pixels[..., 3] > 0) & (pixels[..., :3].sum(-1) < 150)
    height = pixels.shape[0]
    lit = np.mgrid[0:height, 0:pixels.shape[1]][0] < height * 0.45
    pixels[dark & ~lit, :3], pixels[dark & lit, :3] = inks
    body = (pixels[..., 3] > 0) & ~dark
    grey = pixels[..., :3].mean(-1, keepdims=True)
    pixels[body, :3] = (pixels[..., :3] * 0.82 + grey * 0.1 + 14)[body]

    return pixels.round().clip(0, 255).astype(np.uint8)


def pad(pixels, middle, row, half, lift):
    """A leaf lying on the water, seen from its edge, its near side turned up where `lift` says."""
    for x in range(-half, half + 1):
        rise = lift if abs(x) > half - 2 else 0
        for down, tone in ((0, 3 if x < half * 0.3 else 2), (1, 1)):
            if down == 0 or abs(x) < half:
                pixels[row - rise + down, middle + x] = (*PADS[tone], 255)
    pixels[row, middle] = (*PADS[4], 255)


def lotus(frame):
    """A bud on its stalk with its leaf, two pads by its foot. It nods under the rain, all above its waist,
    and the water rings round it."""
    nod = (0, 1, 1, 0)[frame % 4]
    whole = softened(Image.open(DRESS / 'lotus-tall-0.png').convert('RGBA'), OLIVE)
    pixels = np.zeros((32, 44, 4), np.uint8)
    waist = 17
    for part, by in ((slice(0, waist), nod), (slice(waist, 28), 0)):
        source = whole[part]
        spot = pixels[part, 13 + by:13 + by + source.shape[1]]
        spot[source[..., 3] > 0] = source[source[..., 3] > 0]
    pad(pixels, 8, 28, 6, 1 if frame % 4 < 2 else 0)
    pad(pixels, 33, 29, 7, 1 if 0 < frame % 4 < 3 else 0)
    reach = 3 + frame % 4 * 2
    for side in (-1, 1):
        for step in range(2):
            pixels[30, 18 + side * (reach + step)] = (222, 226, 208, 255 - frame % 4 * 50)

    return Image.fromarray(pixels)


def coconuts(frame):
    """Two coconuts low in the water, each on its own beat, a pale line where the water meets them."""
    source = softened(Image.open(DRESS / 'float-coconuts-0.png').convert('RGBA'), UMBER)
    pixels = np.zeros((11, 27, 4), np.uint8)
    halves = ((slice(1, 12), (0, 0, 1, 1)[frame % 4]), (slice(12, 26), (1, 0, 0, 1)[frame % 4]))
    for part, bob in halves:
        nut = source[0:8 - bob, part]
        spot = pixels[bob:8, part]
        spot[nut[..., 3] > 0] = nut[nut[..., 3] > 0]
        left, right = part.start - 1, min(part.stop + 1, 27)
        pixels[8, left + bob:right - bob] = (214, 218, 200, 220)

    return Image.fromarray(pixels)


def pooled():
    out = {f'court-pool-{frame}': pool(frame) for frame in range(FRAMES)}
    for frame in range(4):
        out[f'lotus-{frame}'], out[f'coconuts-{frame}'] = lotus(frame), coconuts(frame)

    return out
