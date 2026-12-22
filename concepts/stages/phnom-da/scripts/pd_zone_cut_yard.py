"""What the yard's wall has that the rest of the cut's walls have not: the sheen of water down its low benches,
the smith's hollow, a candle niche and a root over its broken top. Columns are
offsets in the wall's own picture."""
import numpy as np
from PIL import Image

from pd_hill_kit import picture_of, rgba

SHEEN = np.array((206, 186, 182), float)
ROOT = [(58, 30, 22), (92, 54, 36), (126, 82, 54), (156, 108, 72)]


def sheened(picture, left, band, seed):
    """Thin runs of sheen in rows `band` from column `left` on, where the water slides down the stone."""
    pixels = rgba(picture)
    top, foot = band
    solid = pixels[..., 3] > 0
    rng = np.random.default_rng(seed)
    for x in rng.choice(np.arange(left, pixels.shape[1]), 34, replace=False):
        start = int(rng.integers(top + 4, foot - 10))
        for row in range(start, min(start + int(rng.integers(6, 18)), foot)):
            if solid[row, x]:
                pixels[row, x, :3] += (SHEEN - pixels[row, x, :3]) * 0.35

    return picture_of(pixels)


def niche(picture, x, foot):
    """A small arched niche cut in the stone, its sill lit by the candle that will stand on it."""
    pixels = rgba(picture)
    for row in range(foot - 16, foot):
        up = foot - row
        half = 5 if up < 12 else (5, 4, 3, 2, 1)[up - 12]
        glow = max(0, 1 - up / 14)
        colour = np.array((34, 18, 18)) * (1 - glow) + np.array((132, 70, 40)) * glow
        pixels[row, x - half:x + half, :3] = colour
        pixels[row, x - half - 1, :3] = (186, 120, 80)
        pixels[row, x + half, :3] = (40, 20, 18)
    pixels[foot, x - 7:x + 7, :3] = (210, 140, 82)
    pixels[foot + 1, x - 7:x + 7, :3] = (96, 46, 30)
    pixels[foot - 17, x - 2:x + 2, :3] = (40, 20, 18)

    return picture_of(pixels)


# the dark of a niche with no flame in it, what the day reaches of it, its wet sill, and cold wax
COLD, JAMB, SILL, WAX = ((24, 17, 27), (37, 28, 40)), (112, 90, 98), (146, 128, 132), (118, 108, 106)


def cold_niche(picture, spot, tall, wax):
    """A narrower niche whose candle the rain has put out: the day on its right jamb and its sill, and `wax` off
    its middle the stub."""
    x, foot = spot
    pixels = rgba(picture)
    for down in range(tall):
        row, half = foot - tall + down, (2, 3, 4)[min(down, 2)]
        pixels[row, x - half:x + half, :3] = COLD[down > tall * 0.45]
        pixels[row, x + half, :3] = JAMB
    pixels[foot, x - 5:x + 6, :3] = SILL
    pixels[foot + 1, x - 5:x + 6, :3] = COLD[0]
    pixels[foot - 2:foot, x + wax:x + wax + 2, :3] = WAX
    pixels[foot - 1, x + wax - 1, :3] = WAX

    return picture_of(pixels)


def root(picture, x, top, long, seed):
    """A root over the wall's broken top, hanging down its face and thinning out."""
    pixels = rgba(picture)
    rng = np.random.default_rng(seed)
    column = x
    for row in range(top, top + long):
        column += rng.choice((-1, 0, 0, 0, 1))
        wide = 2 if row < top + long * 0.6 else 1
        for step in range(wide):
            pixels[row, column + step] = (*ROOT[3 - step - (row > top + long * 0.8)], 255)
        pixels[row, column - 1, :3] *= 0.7

    return picture_of(pixels)


# the hollow the smith works in, out of the storm's light: mauve, so whoever fights before it in straw and
# orange stands clear of it, and what the forge lights of it
HOLLOW = np.array([(24, 16, 25), (33, 22, 31), (42, 28, 38), (51, 34, 43), (60, 41, 48), (72, 50, 54)], float)
FORGELIT = np.array([(46, 26, 30), (62, 32, 30), (84, 42, 32), (112, 58, 38)], float)
SOOT = np.array((26, 16, 20), float)


def undercut(picture, box, fire, ramp):
    """A hollow `(left, right, top, foot)` dug under the rock: its own back in its shade, one tone of the
    ramp at a time, warm in steps round `fire`, its brow lit from under, its right jamb facing the flames and
    the soot up the rock over it."""
    left, right, top, foot = box
    pixels = rgba(picture)
    rng = np.random.default_rng(left + top)
    order = {tuple(tone): i for i, tone in enumerate(ramp)}
    brow = np.repeat(rng.integers(0, 4, (right - left) // 4 + 1), 4)[:right - left]
    sides = np.repeat(rng.integers(0, 3, (foot - top) // 5 + 1), 5)
    for x in range(left, right):
        corner = max(0, 6 - (x - left), 6 - (right - 1 - x))
        for row in range(top + brow[x - left] + corner, foot):
            lie = sides[row - top]
            if not left + lie <= x < right - lie:
                continue

            tone = order.get(tuple(pixels[row, x, :3]), 2)
            near = 1 - np.hypot(x - fire[0], (row - fire[1]) * 1.2) / fire[2]
            warm = int(np.clip(np.floor(near * 4.4 - 0.3 + (tone - 3) * 0.6), -1, 3))
            pixels[row, x, :3] = FORGELIT[warm] if warm >= 0 else HOLLOW[max(tone - 1, 0)]
        lit = 1 - abs(x - fire[0]) / fire[2]
        edge = top + brow[x - left] + corner - 1
        pixels[edge, x, :3] = (214, 122, 62) if lit > 0.45 else (150, 80, 54) if lit > 0.1 else ramp[1]
    for row in range(top + 12, foot):
        pixels[row, right - sides[row - top], :3] = (176, 92, 54) if (row * 7) % 11 < 8 else ramp[2]

    return picture_of(sooted(pixels, (fire[0], top), rng))


def sooted(pixels, spot, rng):
    """What the smoke has blackened over the brow, blown to the right as it goes up, in broken steps."""
    middle, foot = spot
    for up in range(18):
        half = 13 - up * 0.5 + rng.uniform(-1.5, 1.5)
        for x in range(round(middle + up * 0.7 - half), round(middle + up * 0.7 + half)):
            row = foot + 2 - up
            if pixels[row, x, 3]:
                share = 0.55 * (1 - up / 18) * (1 if abs(x - middle - up * 0.7) < half * 0.6 else 0.5)
                pixels[row, x, :3] += (SOOT - pixels[row, x, :3]) * np.round(share * 6) / 6

    return pixels


def cooled(picture, box, tint):
    """A stretch `(left, right, top, foot)` out of the low light: whoever fights before it is the warm one."""
    left, right, top, foot = box
    pixels = rgba(picture)
    pixels[top:foot, left:right, :3] *= tint

    return picture_of(pixels)


def darkened(picture, box, share):
    """A stretch that only ever shows through the hollows before it: out of the storm's light."""
    left, right, top, foot = box
    pixels = np.asarray(picture).astype(float)
    pixels[top:foot, left:right, :3] = pixels[top:foot, left:right, :3] * (1 - share) + np.array((20, 11, 16)) * share

    return Image.fromarray(pixels.round().astype(np.uint8))
