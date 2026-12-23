"""The sky over the Gallery Roofs: a low sun at the left behind long bars of cloud, gold round it, teal
high up on the right, and the last blue line of the forest under it."""
import numpy as np
from PIL import Image

from bm_art import pieces, snapped
from bm_kit_matter import noise, ramp

WIDE, TALL = 504, 216
SUN = (121, 86)
HORIZON = 122

AIR = ramp(
    '#3c758f', '#487f94', '#588b98', '#6a989b', '#7fa59b', '#98b197', '#b1bb93', '#c9c18a', '#dcc580', '#ecc977',
    '#f7cd70', '#fdd272', '#ffda7e', '#ffe391', '#ffecab', '#fff5cc',
)
# under a bar of cloud, its body, and the edge the sun is on
CLOUD = ramp('#5f949d', '#86a89c', '#b5b68d', '#e2c37d', '#ffd980', '#ffeaa6', '#fff8d8')
# and the same close by the sun, which shines through its shade
WARM_CLOUD = ramp('#a3a788', '#c2ae7c', '#dfb870', '#f6c669', '#ffdc83', '#ffedb0', '#fffae0')
HILLS = ramp('#6d9fa3', '#86aca2', '#a3b79c', '#c3c190', '#dfc985')


def air():
    x, y = np.meshgrid(np.arange(WIDE), np.arange(TALL))
    down = np.clip(y / HORIZON, 0, 1)
    away = np.hypot(x - SUN[0], (y - SUN[1]) * 1.5)
    glow = np.exp(-away / 90) * 0.47 + np.exp(-away / 21) * 0.24
    light = 0.03 + 0.62 * down ** 0.95 + glow - 0.2 * np.clip((x - 200) / 300, 0, 1) * (1 - 0.35 * down)
    streaks = noise((WIDE, TALL), (54, 3), 4) * 0.5 + noise((WIDE, TALL), (17, 1.4), 9) * 0.35
    level = np.clip(light, 0, 0.97) * (len(AIR) - 1) + streaks

    return AIR[np.clip(level.round(), 0, len(AIR) - 1).astype(int)]


def sun(rgb):
    y, x = np.mgrid[0:TALL, 0:WIDE]
    away = np.hypot(x - SUN[0] + 0.5, y - SUN[1] + 0.5)
    rgb[away < 17.5] = AIR[-3]
    rgb[away < 15] = AIR[-2]
    rgb[away < 12.5] = (255, 252, 232)

    return rgb


def bars():
    """The painting's own clouds, freed of its sky: what stands out of the columns around it."""
    painted = np.asarray(snapped('sky-roofs', keyed=False).convert('RGB')).astype(float)[:98]
    rows = np.pad(painted, ((24, 24), (0, 0), (0, 0)), mode='edge')
    behind = np.median(np.stack([rows[i:i + 98] for i in range(0, 49, 2)]), axis=0)
    apart = np.abs(painted - behind).sum(-1) > 26
    out = np.dstack([painted, np.where(apart, 255, 0)]).astype(np.uint8)
    out[~apart] = 0

    return [picture for _, picture in pieces(Image.fromarray(out), join=2, share=0.12)]


def in_sun(cloud, flip=False, deep=0, tones=CLOUD):
    """A bar laid from its shade to its lit edge, whole from its crest to its foot; `deep` steps darker
    for one high up and far from the sun."""
    if flip:
        cloud = cloud.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    pixels = np.asarray(cloud)
    solid = pixels[..., 3] > 0
    rows = np.arange(cloud.height)[:, None]
    crest = np.where(solid.any(0), solid.argmax(0), cloud.height)[None]
    foot = np.where(solid.any(0), cloud.height - 1 - solid[::-1].argmax(0), -1)[None]
    body = (rows >= crest) & (rows <= foot)

    light = pixels[..., :3].astype(float) @ np.array([0.45, 0.45, 0.1])
    low, high = np.percentile(light[solid], [6, 96])
    painted = np.clip((light - low) / (high - low), 0, 1)
    fallen = 1 - (rows - crest) / np.maximum(foot - crest + 1, 5)
    share = np.where(solid, painted * 0.55 + fallen * 0.45, fallen * 0.8)
    step = np.clip((share * len(tones) - 0.4 - deep).round(), 0, len(tones) - 1).astype(int)
    out = np.zeros_like(pixels)
    out[body, :3] = tones[step][body]
    out[body, 3] = 255

    return Image.fromarray(out)


def hills(rgb):
    """The forest's last line in the haze, warm under the sun and blue to the right."""
    x = np.arange(WIDE)
    crest = 113 + noise((WIDE, 1), (120, 1), 3)[0] * 4 + noise((WIDE, 1), (26, 1), 5)[0] * 2 + noise((WIDE, 1), (7, 1), 6)[0]
    warm = np.clip(1.15 - np.abs(x - SUN[0]) / 260, 0, 1)
    rows = np.arange(TALL)[:, None]
    under = rows >= crest.round()[None]
    level = warm[None] * 3.2 + noise((WIDE, TALL), (30, 2), 8) * 0.6 + np.clip((rows - 122) / 40, 0, 1) * 1.6
    tones = HILLS[np.clip(level.round(), 0, len(HILLS) - 1).astype(int)]
    rgb[under] = tones[under]

    return rgb


def sky(places):
    picture = Image.fromarray(hills(sun(air())).round().astype(np.uint8)).convert('RGBA')
    clouds = bars()
    for number, x, y, flip, deep in places:
        cloud = clouds[number]
        by_sun = abs(x + cloud.width / 2 - SUN[0]) < 90 and y > 66
        bar = in_sun(cloud, flip, deep, WARM_CLOUD if by_sun else CLOUD)
        picture.alpha_composite(bar, (max(x, 0), y), (max(-x, 0), 0))

    return picture


def carried(places, width=700):
    """The bars that move, on a layer that follows itself without a seam."""
    out = Image.new('RGBA', (width, TALL))
    clouds = bars()
    for number, x, y, flip, deep in places:
        bar = in_sun(clouds[number], flip, deep)
        out.alpha_composite(bar, (min(x, width - bar.width), y))

    return out


def haze(width=640):
    """The evening's own mist over the far crowns, in long flat strands that thin out at their ends."""
    y, x = np.mgrid[0:TALL, 0:width]
    out = np.zeros((TALL, width, 4), np.uint8)
    drawn = noise((width, TALL), (64, 5), 41) * 0.62 + noise((width, TALL), (21, 2), 42) * 0.38
    band = np.clip(1 - np.abs(y - 117) / 17, 0, 1)
    for least, alpha in ((0.24, 46), (0.4, 84), (0.55, 120)):
        out[drawn * 0.7 + band * 0.62 - 0.2 > least] = (*AIR[12].astype(int), alpha)

    out[band == 0] = 0

    return Image.fromarray(out)


# which bar, where, turned over, and how deep in the shade: the sun shows between two of them
BARS = [
    (1, 262, 80, True, 0.4), (3, 118, 78, False, 0), (6, 28, 97, False, 0), (0, 150, 95, True, 0.2), (6, 392, 104, False, 0.2),
]
# and those the high wind carries across, each whole on their own layer
CARRIED = [(0, 206, 33, False, 0.6), (3, 30, 40, True, 0.7), (0, 404, 57, True, 0.1), (3, 330, 62, True, 0.7), (1, 96, 60, False, 0.3), (1, 560, 38, True, 0.7)]
