"""The day's own light in the Drowned Fields: where the straw-pale break in the sky lets it through, four
slanting shafts, each let down on one thing of its screen, and what each makes of the very pixels it
falls on. All of it is laid as added light. `ROAD` is the road drawn alone (its tiles, dressing and decks
on clear air), a pixel a pixel, its first column the world's: draw it again when the road changes."""
from pathlib import Path

import numpy as np
from PIL import Image

from pd_zone_fields_hang import in_its_shade
from pd_zone_fields_shore import PEWTER
from pd_zone_fields_tools import blank, picture

ROAD = np.asarray(Image.open(Path(__file__).with_name('pd_zone_fields_road.png')).convert('RGBA'))
STRAW = np.array((255, 244, 206), float)
# how many columns the light goes to the right for each row down
SLANT = 0.8
# each shaft: the row it is measured on, its first and last world column there, its first row and the
# row it ends on
SHAFTS = {
    'landing': (184, 234, 296, 20, 186),
    'rick': (100, 572, 624, 16, 124),
    'boat': (100, 806, 874, 16, 142),
    'bank': (152, 1066, 1134, 18, 192),
}
# the beams a shaft is made of: where across it each lies, as shares of its breadth, and how bright
BEAMS = ((0.0, 0.34, 0.8), (0.4, 0.52, 0.55), (0.56, 0.94, 1.0), (0.97, 1.06, 0.4))
RAY_LEVEL, STEPS = 62, 7


def across(name, x, y):
    """How far across a shaft each spot lies: 0 at its left edge, 1 at its right."""
    row, first, last, _, _ = SHAFTS[name]

    return (x - (y - row) * SLANT - first) / (last - first)


def box_of(name, pad=8):
    row, first, last, top, foot = SHAFTS[name]
    left, right = first + (top - row) * SLANT - pad, last + (foot - row) * SLANT + pad

    return round(left), top, round(right - left), foot - top


def beams(share, between):
    """How bright the air is there: the beams, their edges let go over a few pixels, and some of it between
    them."""
    out = np.clip(np.minimum(share, 1 - share) / 0.07 + 0.35, 0, 1) * between
    for start, end, strong in BEAMS:
        edge = np.minimum(share - start, end - share)
        out = np.maximum(out, np.clip(edge / 0.07 + 0.35, 0, 1) * strong)

    return out


def stepped(level, steps=STEPS):
    return np.floor(np.clip(level, 0, 1) * steps + 0.5) / steps


def ray(name):
    """The shaft in the air: it comes on under the clouds, and is brightest a little over what it lights."""
    left, top, width, height = box_of(name)
    y, x = np.mgrid[0:height, 0:width].astype(float)
    down = y / height
    along = np.clip(down / 0.42, 0, 1) ** 1.3 * np.clip((1 - down) / 0.1 + 0.25, 0, 1)
    level = stepped(beams(across(name, x + left, y + top), 0.24) * along)

    return added(level[..., None] * STRAW / 255 * RAY_LEVEL)


def added(rgb):
    """A picture laid as added light: clear where it adds nothing."""
    out = np.zeros((*rgb.shape[:2], 4), np.uint8)
    out[..., :3] = np.clip(rgb, 0, 255).round()
    out[..., 3] = np.where(out[..., :3].max(-1) > 2, 255, 0)
    out[out[..., 3] == 0] = 0

    return picture(out)


def turned_to_day(solid):
    """Each pixel's share of the light by how it is turned: the rim up and to the left takes it whole, the
    two behind it less, the rest a little."""
    padded = np.pad(solid, ((3, 0), (3, 0)))
    clear = [~padded[3 - i:solid.shape[0] + 3 - i, 3 - i:solid.shape[1] + 3 - i] for i in range(4)]
    above = ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    left = ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    share = np.full(solid.shape, 0.34)
    for i, strong in ((3, 0.5), (2, 0.66), (1, 0.85)):
        share[clear[i]] = strong
    share[above | left] = 1.0

    return share * solid


# the row under which a bank is hollow, or the leaning trunk's roots hang, and how thin what hangs there is
HOLLOW = {'rick': (126, 5), 'bank': (160, 10)}


def lit(name):
    """What the shaft makes of the road's own pixels: each as much brighter as its colour gives back, in
    the beams' own slant."""
    left, top, width, height = box_of(name)
    height = min(height + 24, 216 - top)
    room = np.zeros((height, width, 4))
    first = max(0, left)
    piece = ROAD[top:top + height, first:left + width]
    room[:, first - left:first - left + piece.shape[1]] = piece
    y, x = np.mgrid[0:height, 0:width].astype(float)
    solid = room[..., 3] > 200
    ink = room[..., :3].max(-1) < 44
    low = np.clip((SHAFTS[name][4] + 22 - (y + top)) / 26, 0, 1)
    level = stepped(beams(across(name, x + left, y + top), 0.55) * turned_to_day(solid) * low, 6) * ~ink

    if name in HOLLOW:
        under, thin = HOLLOW[name]
        level *= in_its_shade(solid, under - top, thin)

    # what is pale already takes little more, or it burns out to white
    level *= np.clip(1.35 - room[..., :3].mean(-1) / 190, 0.25, 1)

    return added(room[..., :3] * (STRAW / 255) * level[..., None] * 0.95 + level[..., None] * STRAW * 0.1 * solid[..., None])


def sun_on_water(beat, width=84, tall=13):
    """Where the last shaft reaches the flood: level strokes of the pale sky, thick in its middle, let go
    at both ends, each frame a pixel or two on."""
    out = blank(width, tall)
    random = np.random.default_rng(61)
    for row in range(tall):
        for _ in range(9 if row % 2 else 5):
            start, long = random.normal(width / 2 + row * SLANT, width / 5.5), int(random.integers(3, 11))
            start = round(start + (beat if row % 3 else -beat))
            strong = max(0, 1 - abs(start + long / 2 - width / 2 - row) / (width / 2))
            tone = np.array(PEWTER) * (0.2 + 0.42 * strong) * (0.6 if (row + beat) % 4 == 0 else 1)
            for x in range(max(0, start), min(width, start + long)):
                out[row, x] = (*tone.round().astype(int), 255)

    return picture(out)


def day_pieces():
    out = {f'fields-sunwater-{beat}': sun_on_water(beat) for beat in range(4)}
    for name in SHAFTS:
        left, top, width, _ = box_of(name)
        out[f'fields-ray-{name}'], out[f'fields-lit-{name}'] = ray(name), lit(name)
        print(f'{name}: middle {left + width / 2 - 300}, first row {top}')

    return out
