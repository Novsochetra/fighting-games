"""The back plate of the Rubble Field: gold air between pale trunks, a roof of leaves with the day coming
through its gaps. After field-back, its dark half brought into the light of the other."""
import numpy as np

from bm_art import snapped
from bm_kit_matter import noise
from bm_scene_field_leaves import leafy
from bm_scene_field_tones import FAR_LEAF, FAR_TRUNK, GLOW, in_tones, lightness, picture, stretched

WIDTH, HEIGHT = 480, 216
ROOF_FOOT = 58
AGAIN = 160
FLOOR = 134


def parts(rgb, light, across):
    """Which pixels are trunk, lit air, a gap in the roof, or leaves in shade. The painting's right half
    lies in the dark, so its trunks are looked for lower."""
    most, least = rgb.max(-1), rgb.min(-1)
    grey = (most - least) / np.maximum(most, 1)
    rows = np.arange(len(rgb))[:, None]
    dim = np.interp(across, [0, 230, 262], [100, 100, 82])[None]
    air = (grey > 0.5) & (light > 72) & (rgb[..., 0] >= rgb[..., 1])
    trunk = (grey <= 0.5) & (light > np.where(rows < 48, 112, dim))
    gap = (rows < ROOF_FOOT) & (light > 158) & (rgb[..., 0] > rgb[..., 1] + 11)

    return air & ~gap, trunk & ~gap, gap


def sunk(light, across):
    """The painting darkens to the right: as light there as on its left."""
    return light + np.interp(across, [0, 200, 270, 393], [0, 4, 26, 34])


def floor():
    """Pale ground in the mist, with a few level streaks of fallen leaves in the sun."""
    tall = HEIGHT - FLOOR
    out = np.empty((tall, WIDTH, 3))
    out[:] = FAR_TRUNK[4]
    out[np.arange(tall)[:, None] > 9 + 5 * noise((WIDTH, tall), (60, 8), 3)] = FAR_TRUNK[3]
    streaks = noise((WIDTH, tall), (26, 3), 5)
    out[streaks > 0.38] = FAR_LEAF[5]
    out[streaks > 0.58] = GLOW[4]

    return out


def lobes(heads):
    """Boughs that hang down over the trunks' heads: the painting's trunks end where its dark roof began.
    `heads`: the columns one of them stands in."""
    random = np.random.default_rng(19)
    day = noise((WIDTH, 64), (34, 13), 8)
    spots = []
    for x in np.arange(-6, WIDTH + 6, 4.6):
        depth = 50 + 13 * np.sin(x / 15) * np.sin(x / 37 + 2) + random.uniform(-4, 4)
        depth = max(depth, 54) if heads[int(np.clip(x, 0, WIDTH - 1))] else depth
        for y in np.arange(depth, -8, -5):
            # the sun gets at some of the boughs from over them, and leaves others in each other's shade
            sun = 0.26 * day[int(np.clip(y, 0, 63)), int(np.clip(x, 0, WIDTH - 1))]
            tone = 0.36 + 0.16 * min(1, (depth - y) / 16) + sun + random.uniform(-0.08, 0.1)
            spots.append((x + random.uniform(-4, 4), y, random.uniform(3.2, 6), tone))

    return leafy(WIDTH, HEIGHT, sorted(spots, key=lambda spot: -spot[1] + random.uniform(-6, 6)), 20, contrast=0.18)


def plate():
    whole = np.asarray(snapped('field-back', keyed=False).convert('RGB')).astype(float)
    # its left, whole, then a stretch of its right half again behind the last trunk
    source = np.concatenate([whole, whole[:, AGAIN:AGAIN + WIDTH - whole.shape[1]]], axis=1)
    across = np.concatenate([np.arange(whole.shape[1]), np.arange(AGAIN, AGAIN + WIDTH - whole.shape[1])])
    light = sunk(lightness(source), across[None])
    air, trunk, gap = parts(source, light, across)
    rows = np.arange(len(source))[:, None]

    glow = in_tones(stretched(light, 70, 205), GLOW)
    bark = in_tones(stretched(light, 74, 206), FAR_TRUNK)
    leaf = in_tones(stretched(light + np.clip(rows - 40, 0, 60) * 0.5, 28, 132), FAR_LEAF)
    out = np.where(air[..., None], glow, np.where(trunk[..., None], bark, leaf))
    roof = lobes(trunk[52])[:len(out)]
    out = np.where(np.isnan(roof)[..., None], out, in_tones(np.nan_to_num(roof), FAR_LEAF))
    out = np.where(gap[..., None], GLOW[-1], out)
    out = np.concatenate([out[:FLOOR], floor()])

    return picture(out, np.ones(out.shape[:2], bool))
