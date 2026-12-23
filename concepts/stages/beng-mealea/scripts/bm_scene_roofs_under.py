"""What stands open under the roofs: the first gallery's pillars, and the inside of the one under the camp."""
import numpy as np
from PIL import Image

from bm_art import pieces, shrunk, snapped
from bm_kit_matter import noise, ramp
from bm_scene_roofs_courses import COLD
from bm_scene_roofs_pillars import broken, overgrown
from bm_scene_roofs_tones import CHATGPT, lightness, lit_edge, toned

# a thing in its own shade against the light: blue, with the sun along its left
SHADED = ramp('#1a3650', '#234665', '#30577a', '#44708e', '#6a8d9b', '#a3aa8f', '#dfc181')
GOLD = (253, 219, 124)
# the row the floors under the roofs lie on
UNDER = 200
DUSK = ramp('#c09152', '#e9b957', '#fdcf6d', '#ffe391')


def petals(pixels, head, tall):
    """A band of upright lotus petals round the shaft, in place of leaves too small to read."""
    wide = pixels.shape[1]
    band = pixels[head:head + tall]
    inside = band[..., 3] > 0
    band[inside, :3] = SHADED[1]
    for first in range(3, wide - 4, 5):
        for x, start, tone in ((0, 4, 5), (1, 2, 4), (2, 2, 4), (3, 4, 2)):
            band[start:tall - 1, first + x, :3] = SHADED[tone]

    band[0][inside[0], :3] = SHADED[4]
    band[tall - 1][inside[tall - 1], :3] = SHADED[4]


def caught(picture, seed):
    """The sun finds the edge of a pillar stone by stone, and less of it the nearer the floor."""
    pixels = np.asarray(picture).copy()
    tall = pixels.shape[0]
    rim = (pixels[..., :3] == GOLD).all(-1) & (pixels[..., 3] > 0)
    worn = noise((24, max(tall, 24)), (24, 6), seed + 3)[:tall, :1] - np.arange(tall)[:, None] / tall * 0.55
    for under, tone in ((-0.05, 6), (-0.3, 5), (-0.6, 3)):
        pixels[rim & (worn < under), :3] = SHADED[tone]

    return Image.fromarray(pixels)


def pillar(height, seed=0):
    """The set piece's square pillar, whole from its capital to its foot."""
    whole = pieces(snapped(CHATGPT / 'cloister.png'))[1][1]
    shaft = whole.crop((3, 15, whole.width - 3, whole.height - 12))
    small = np.asarray(shrunk(toned(shaft, SHADED, 30, 225, gamma=1.3), height=56)).copy()
    petals(small, 20, 10)
    # it is lengthened by plain shaft and one joint: a band of it over and over looks like a shutter
    longer = height - 56
    rows = [*range(38), *(35 if i == longer // 2 else 39 for i in range(longer)), *range(38, 56)]

    return caught(lit_edge(Image.fromarray(small[rows]), GOLD), seed)


def stump():
    """What is left of one: broken over its leaf band, the rest of it lies beside it."""
    pixels = np.asarray(pillar(56)).copy()
    x = np.arange(pixels.shape[1])
    pixels[np.arange(56)[:, None] < 31 + (np.abs(x - 8) // 2)[None]] = 0

    return Image.fromarray(pixels)


def drum():
    """The fallen length of the same pillar, on its side."""
    laid = shrunk(toned(pieces(snapped(CHATGPT / 'cloister.png'))[1][1].crop((7, 17, 38, 60)), SHADED, 30, 225, gamma=1.3), height=26)
    turned = np.rot90(np.asarray(laid)).copy()
    pale = np.any([(turned[..., :3] == SHADED[tone].astype(int)).all(-1) for tone in (4, 5, 6)], axis=0) & (turned[..., 3] > 0)
    turned[pale, :3] = SHADED[3]
    solid = turned[..., 3] > 0
    top = solid & ~np.roll(np.pad(solid, 1), 1, 0)[1:-1, 1:-1]
    turned[top, :3] = GOLD

    return Image.fromarray(turned)


# how wide a turned baluster is, row by row, as they stand in every window of the temple
TURNED = (5, 5, 3, 3, 5, 5, 5, 3, 3, 3, 5, 5)


def window(wide, tall, seed):
    """A window of turned balusters with the low sun behind it, its frame caught along the sill."""
    y, x = np.mgrid[0:tall, 0:wide]
    leaves = noise((wide, tall), (7, 5), seed) * 0.9
    rgb = DUSK[np.clip((y / tall * 3 + leaves).round(), 0, 3).astype(int)].copy()
    for middle in range(7, wide - 3, 8):
        half = np.array([TURNED[row % len(TURNED)] for row in range(tall)])[:, None] // 2
        post = np.abs(x - middle) <= half
        rgb[post] = SHADED[1]
        rgb[post & (x == middle - half)] = SHADED[5]

    frame = (x < 3) | (x >= wide - 3) | (y < 3) | (y >= tall - 4)
    rgb[frame] = SHADED[2]
    rgb[(x == 2) | (y == 2) | (x == wide - 1) | (y == tall - 1)] = SHADED[0]
    rgb[(y == tall - 4) & (x > 2) & (x < wide - 3)] = GOLD
    rgb[(x == wide - 3) & (y > 2) & (y < tall - 4)] = SHADED[5]

    return Image.fromarray(np.dstack([rgb, np.full((tall, wide), 255)]).astype(np.uint8))


def bars(rgb, first, floor, wide):
    """The light of a window on the paving, cut by its balusters, leaning away from the sun."""
    y, x = np.mgrid[0:rgb.shape[0], 0:rgb.shape[1]]
    along = x - first - (y - floor) * 1.4
    lit = (along >= 0) & (along < wide) & (along % 8 > 3) & (y >= floor - 9) & (y < floor)
    rgb[lit] = DUSK[1]
    rgb[lit & (y < floor - 6)] = DUSK[0]


def arcade():
    """Columns 1 to 10: the pillars, one of them down."""
    left, top, floor = 8, 128, 200
    out = Image.new('RGBA', (160, floor + 2 - top))
    for x, picture in ((26, broken(pillar(56), SHADED)), (112, overgrown(pillar(64, 4), SHADED)), (66, stump())):
        out.alpha_composite(picture, (left + x - picture.width // 2, floor - top - picture.height + 1))

    fallen = drum()
    out.alpha_composite(fallen, (left + 82 - fallen.width // 2, floor - top - fallen.height + 1))

    return out


def inner_wall(wide, top, start, lift=0.0):
    """A length of the gallery's painted wall in the shade, from the screen's row `top` down."""
    painted = np.asarray(snapped('pass-back', keyed=False).convert('RGB')).astype(float)
    light = lightness(painted)[172 - (UNDER - top):178, start:start + wide]
    even = np.convolve(np.pad(light.mean(0), 40, mode='edge'), np.ones(81) / 81, 'valid')
    light = light * (light.mean() / even)[None]
    y = np.arange(light.shape[0])[:, None]
    share = np.clip((light - 26) / 190, 0, 1) * 0.42 + 0.1 + lift + 0.14 * np.clip((y - 12) / 50, 0, 1)
    level = share * (len(COLD) - 1) + noise((wide, light.shape[0]), (22, 12), 6) * 0.3

    return COLD[np.clip(level.round(), 0, len(COLD) - 1).astype(int)]


def whole(rgb):
    return Image.fromarray(np.dstack([rgb, np.full(rgb.shape[:2], 255)]).astype(np.uint8))


def undercroft():
    """Columns 46 to 56: the wall, two windows with the sun behind them, and their light on the floor."""
    top = 132
    rgb = inner_wall(176, top, 184)
    bars(rgb, 46, UNDER - top, 44)
    bars(rgb, 128, UNDER - top, 44)
    out = whole(rgb)
    for left, seed in ((14, 3), (96, 8)):
        out.alpha_composite(window(52, 34, seed), (left, 8))

    return out
