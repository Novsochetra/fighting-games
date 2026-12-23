"""The giant in the middle of the zone's last screen: one shaft breaks on the ribs of its left flank, and there the monks have
tied a saffron cloth round it, as they do to a tree that is not to be felled. Its right side stays deep in the shade, and so
does its very edge, or it would melt into the gold air behind it."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_field_heaps import shown
from bm_scene_field_rebark import edges
from bm_scene_field_tones import GIANT

# no brighter than the stems round it: the door in the gallery's end is the light of this screen
GOLD_BARK = ramp('#21484a', '#35604f', '#55785a', '#7c9361', '#a3a868', '#c4bb74', '#dccf8a')
SAFFRON = ramp('#5b3a2a', '#8c5227', '#b9702a', '#dc9438', '#f2bd5e', '#fbe09a')
# the rows the shaft reaches, how far across the stem it gets, the cloth's rows and how far it sags in front
SHAFT, FLANK = (26, 168), 0.5
CLOTH, SAG = (92, 100), 3
# the ends of its knot: (how far over from the knot, how long, how wide)
TAILS = ((-1, 17, 3), (3, 12, 3))
SHADE = 0.6
# how far across from its left side the stem's own edge stays cool
EDGE = 0.045


def place(light):
    """How far across the stem each pixel is, 0 its left edge and 1 its right one."""
    left, right = edges(light)

    return (np.arange(light.shape[1])[None] - left[:, None]) / np.maximum(right - left, 1)[:, None]


def ribs(light, seed, long):
    """What each strip of its bark has for itself from its top down, -1 to 1: a strip follows the stem as that widens."""
    tall = len(light)
    lanes = noise((64, max(16, tall)), (2.2, long), seed)[:tall]
    lane = np.clip(place(light) * 34, 0, 63).astype(int)

    return np.take_along_axis(lanes, lane, 1)


def struck(light, seed=8):
    """Where the shaft lies on it: whole strips of bark, each as far up and down as it stands out to the day, the wider
    apart the further round the stem they are."""
    down = np.arange(len(light))[:, None]
    ends = np.minimum(1, np.minimum(down - SHAFT[0], SHAFT[1] - down) / 34)

    return (place(light) + ribs(light, seed, 44) * 0.22 < FLANK * ends) & (place(light) > EDGE) & ~np.isnan(light)


def cloth(light, seed=3):
    """Its light: folds that run round the stem and sag, a knot on the lit side, two ends that hang from that."""
    across = place(light)
    round_ = np.interp(across, (0, 0.08, 0.3, 0.55, 0.8, 1), (0.5, 0.8, 0.74, 0.5, 0.3, 0.14))
    down = np.arange(len(light))[:, None] - SAG * (1 - (across * 2 - 1) ** 2)
    inside = (down >= CLOTH[0]) & (down < CLOTH[1]) & ~np.isnan(light)
    fold = np.where((down - CLOTH[0] + across * 5) % 4 < 1, -0.24, 0)
    out = np.where(inside, round_ + fold, np.nan)

    row = CLOTH[0] + 4
    x = int(edges(light)[0][row] + (edges(light)[1][row] - edges(light)[0][row]) * 0.26)
    for over, long, wide in TAILS:
        for step in range(long):
            sway = round(np.sin(step / 4 + seed) * 0.8)
            tone = np.array((0.86, 0.66, 0.4))[:wide] - 0.012 * step
            out[row + 3 + step, x + over + sway:x + over + sway + wide] = tone

    out[row:row + 5, x:x + 5] = ((0.7, 0.9, 0.9, 0.6, 0.4), (0.9, 1, 0.8, 0.5, 0.3), (0.8, 0.9, 0.7, 0.4, 0.3), (0.5, 0.7, 0.5, 0.3, 0.2), (0.2, 0.3, 0.3, 0.2, 0.2))

    return out


def robed(light, toned):
    """`toned` is its light as the haze leaves it."""
    out = shown(np.where(np.isnan(light), np.nan, toned * SHADE), GIANT)
    out.alpha_composite(shown(np.where(struck(light), np.clip(light, 0, 0.95), np.nan), GOLD_BARK))
    # the cloth casts its own shade on the bark under it
    robe = cloth(light)
    under = ~np.isnan(np.roll(robe, 2, 0)) & np.isnan(robe) & ~np.isnan(light)
    out.alpha_composite(shown(np.where(under, 0.16, np.nan), GIANT))
    out.alpha_composite(shown(robe, SAFFRON))

    return out
