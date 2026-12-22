"""The Laterite Cut's nearest things, nearly black against the play: the front layer's ferns kept, and
in place of most of them taro, reeds, mooring stakes and a block the crane let go of, so no one shape comes
back along the road. Two layers: what bends in the wind and what does
not. Columns are the front layer's own, rows rows of the screen."""
import numpy as np
from PIL import Image, ImageDraw

from pd_art import home
from pd_hill_kit import picture_of
from pd_zone_cut_fore_things import HEIGHT, TEAL, mooring, snapped, sunken

WIDTH = 2080
# the ferns that stay, by their columns in `cut-front`
FERNS = [(40, 166), (1087, 1199), (1940, 2080)]
# the one before the gully stands this much deeper, so its fronds stay under the feet of whoever fights there
DEEPER = {1087: 12}


def filled(pixels, points, tone):
    mask = Image.new('L', (WIDTH, HEIGHT))
    ImageDraw.Draw(mask).polygon([tuple(map(round, point)) for point in points], fill=255)
    pixels[np.asarray(mask) > 0] = (*TEAL[tone], 255)


def leaf(pixels, stem, angle, size):
    """A taro leaf hanging off its stalk's end: a long heart, its upper half catching the light."""
    length, wide = size
    along = np.array((np.cos(angle), np.sin(angle)))
    across = np.array((-along[1], along[0]))
    shares = np.linspace(0, 1, 12)
    half = wide / 2 * np.sin(np.pi * shares ** 0.75)
    upper = [stem + along * length * share + across * reach for share, reach in zip(shares, half)]
    lower = [stem + along * length * share - across * reach for share, reach in zip(shares, half)]
    filled(pixels, lower + upper[::-1], 1)
    filled(pixels, upper + [stem + along * length * share for share in shares[::-1]], 2)
    for share in shares[2:-2]:
        x, y = np.round(stem + along * length * share).astype(int)
        pixels[y, x] = (*TEAL[3], 255)


def taro(pixels, middle):
    """Five leaves on arching stalks out of one clump."""
    for shift, top, angle, size in ((-30, 188, 2.3, (24, 15)), (-12, 178, 1.9, (27, 17)), (6, 181, 1.0, (28, 17)),
                                    (24, 191, 0.7, (22, 14)), (38, 199, 1.1, (16, 10))):
        base, end = np.array((middle + shift / 3, 215.0)), np.array((middle + shift, float(top)))
        for share in np.linspace(0, 1, 60):
            x, y = base + (end - base) * share + np.array((np.sin(share * np.pi) * shift * 0.2, 0))
            pixels[int(y), int(x)] = (*TEAL[1], 255)
        leaf(pixels, end, angle, size)


def reeds(pixels, left, right, seed):
    """Blades bent right by the wind, broad at the foot and dark, two of them with a seed head."""
    rng = np.random.default_rng(seed)
    for i, x in enumerate(np.sort(rng.integers(left, right, 11))):
        tall, bend = int(rng.integers(16, 32)), rng.uniform(3, 9)
        tone = int(rng.integers(0, 3))
        for step in range(tall):
            share = step / tall
            column, row = int(round(x + bend * share ** 2)), 215 - step
            wide = 3 if share < 0.25 else 2 if share < 0.6 else 1
            pixels[row, column:column + wide] = (*TEAL[tone], 255)
            pixels[row, column] = (*TEAL[tone + 1], 255)
        if i in (3, 8):
            head = (int(round(x + bend * 0.7)), 215 - int(tall * 0.8))
            pixels[head[1]:head[1] + 6, head[0]:head[0] + 2] = (*TEAL[0], 255)
            pixels[head[1], head[0]] = (*TEAL[3], 255)


def fore_layers():
    """`cut-fore-plants`: ferns, taro and reeds; `cut-fore-things`: the stakes and the block."""
    front = np.asarray(Image.open(home('cut-front.png')).convert('RGBA')).astype(float)
    plants, things = np.zeros_like(front), np.zeros_like(front)
    for left, right in FERNS:
        down = DEEPER.get(left, 0)
        plants[down:, left:right] = front[:HEIGHT - down, left:right]
    taro(plants, 552)
    reeds(plants, 742, 800, 4)
    reeds(plants, 1440, 1494, 9)
    reeds(plants, 1700, 1732, 12)
    mooring(things, 676)
    snapped(things, 1540)
    sunken(things, 1764)

    return {'cut-fore-plants': picture_of(plants), 'cut-fore-things': picture_of(things)}
