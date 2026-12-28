"""What the Numbering Yard's own pieces are drawn with: dressed stones, squared timber and round logs at any
slant, twisted rope, sand and small lanterns, all in tones that turn into the kit's own colours at the end.

A piece is a list of layers, each `(tones, ramp)`; `piece(...)` paints them one over the other. Light falls
from the upper left. Whole pixels only.
"""
import numpy as np
from PIL import Image

from bc_ec_common import cleaned
from bc_ec_lib import capped
from bc_kit_shade_matter import calmed, noise, paint, ramp, stacked
from bc_kit_shade_stones import Stone, each, pile, shaded
from bc_kit_shade_yard import CREAM, GREY, HONEY, ROPE as CORD
from bc_kit_shade_yard import SPEC

STONE = np.array([CREAM, HONEY, GREY])
# the raiders' timber: red-brown, a step quieter than the lamps
TIMBER = ramp('#1a222c', '#38302f', '#5b4034', '#80573d', '#a4744b', '#c79660', '#e6c088')
# the kit's rope with a dark line to end on
ROPE = np.concatenate([ramp('#1f2c34'), CORD])
IRON = ramp('#14212b', '#24363f', '#3b4f55', '#5e7170', '#8f9c90', '#c9cdb4')
CANE = ramp('#26303a', '#54463a', '#836545', '#b28f58', '#d8ba7c', '#f2dfae')
CLOTH = ramp('#22333c', '#3d4f50', '#5a6855', '#7c8464', '#a2a27a', '#c6c196')
WATER = ramp('#1d4a58', '#2f6f78', '#57989a', '#93c4ba', '#cfe6d2', '#f6faea')
FIRE = ramp('#7a3a20', '#c0692a', '#f0a03c', '#ffd070', '#fff0b8', '#fffbe6')
STALK = ramp('#22343a', '#4a5548', '#7a7852', '#a89c62', '#d2c384')


def tones_of(width, height):
    return np.full((height, width), np.nan)


def stones(size, boxes, seed, base=4.7, **spec):
    """Dressed stones: each box is (left, top, wide, tall) and, if it needs one, its tilt. Returns a layer."""
    random = np.random.default_rng(seed)
    width, height = size
    # the sheet wraps round, so it is drawn with a margin and cut
    out, margin = [], 24
    for left, top, wide, tall, *tilt in boxes:
        chip = (int(random.integers(0, 4)), random.uniform(0.16, 0.3) * min(wide, tall)) if random.random() < 0.35 and min(wide, tall) > 8 else ()
        out.append(Stone(left + wide / 2 + margin, top + tall / 2 + margin, wide - 0.8, tall - 0.8, tilt[0] if tilt else 0, random.uniform(1.2, 2.4), chip,
                         int(random.choice(3, p=SPEC['mix'])), random.normal(0, 0.28), 1.0, random.uniform(0.2, 0.8), tuple(random.uniform(-0.6, 0.6, 4))))

    whole = (width + margin * 2, height + margin * 2)
    look = {**SPEC, 'base': base, 'rough': 0.45, **spec}
    laid = pile(whole, out, seed + 1, warp=0.35, joint=1.0)
    tones = np.where(laid['deep'] == -0.5, 0.2, np.where(laid['deep'] > 0, calmed(shaded(laid, look)), np.nan))
    cut = (slice(margin, margin + height), slice(margin, margin + width))

    return tones[cut], STONE, each(laid, 'kind')[cut]


def timber(size, start, end, thick, seed=1, base=3.5, ring=True):
    """A squared beam from one point to another, its grain along it, lit on its upper left side."""
    width, height = size
    (ax, ay), (bx, by) = start, end
    long = np.hypot(bx - ax, by - ay)
    along = np.array([bx - ax, by - ay]) / long
    across = np.array([-along[1], along[0]])
    # the side that looks up, or left if the beam stands
    if across @ np.array([-0.55, -0.835]) > 0:
        across = -across

    y, x = np.mgrid[:height, :width] + 0.5
    run = (x - ax) * along[0] + (y - ay) * along[1]
    side = (x - ax) * across[0] + (y - ay) * across[1] + thick / 2
    grain = noise((max(64, int(long) + 8), 32), (17, 2.2), seed)
    lines = grain[np.clip(side.astype(int), 0, 31), np.clip(run.astype(int), 0, grain.shape[1] - 1)]
    tones = base + np.where(lines > 0.4, 0.8, 0) - np.where(lines < -0.42, 0.9, 0)
    tones = np.select([side < 1, side > thick - 1, side > thick - 2.2], [base + 1.9, base - 2.2, base - 1.1], tones)
    tones = np.where((run < 1) & (side < thick - 1), base + 1.2, np.where(run > long - 1, base - 1.6, tones))
    inside = (run >= 0) & (run <= long) & (side >= 0) & (side <= thick)
    edge = (run >= -1) & (run <= long + 1) & (side >= -1) & (side <= thick + 1)

    return np.where(inside, np.clip(tones, 1, None), np.where(edge & ring, 0, np.nan))


def over(under, layer):
    """One layer of tones laid on another of the same ramp."""
    return np.where(np.isnan(layer), under, layer)


def beams(size, parts, seed=1, **look):
    """Many timbers in one layer: each part (start, end, thick)."""
    out = tones_of(*size)
    for i, (start, end, thick, *base) in enumerate(parts):
        out = over(out, timber(size, start, end, thick, seed + i * 7, **({'base': base[0]} if base else {}), **look))

    return out


def rope(out, points, width=2):
    """A twisted rope along straight stretches of points, `width` 2 or 3."""
    height, across = out.shape
    count = 0
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        steps = max(abs(bx - ax), abs(by - ay), 1)
        for i in range(int(steps) + 1):
            x, y = round(ax + (bx - ax) * i / steps), round(ay + (by - ay) * i / steps)
            for side in range(width):
                if 0 <= y < height and 0 <= x + side < across:
                    out[y, x + side] = (4.8, 3.6, 2.2)[(count // 2 + side) % 3 if width > 2 else side + (count % 4 > 1)]
            count += 1

    return out


def ringed(out):
    """A dark line round a layer, on the pixels beside it."""
    solid = ~np.isnan(out)
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]

    return np.where(near & ~solid, 0, out)


def lashing(out, box):
    """Rope wound round a beam: rows of light turns with a dark line between."""
    left, top, right, foot = box
    for y in range(top, foot):
        out[y, left:right] = (4.8, 3.4, 1.0)[(y - top) % 3]
        out[y, right - 1] = 1.2

    return out


def slack_rope(out, start, end, sag, width=2):
    (ax, ay), (bx, by) = start, end
    points = [(round(ax + (bx - ax) * share), round(ay + (by - ay) * share + sag * 4 * share * (1 - share)))
              for share in np.linspace(0, 1, 13)]

    return rope(out, points, width)


def piece(*layers):
    """Layers `(tones, ramp)` or `(tones, ramps, which)` painted one over the other."""
    return Image.fromarray(stacked(*[paint(*layer) for layer in layers]), 'RGBA')


def laid_on(base, *parts):
    """Pictures `(picture, x, y)` put onto a picture, what stands past it cut."""
    out = base.copy()
    for picture, x, y in parts:
        out.alpha_composite(picture, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))

    return out


def shaded_toward(picture, colour, share):
    """A flat cool shade over a picture: `share` a number, or one for each row."""
    values = np.asarray(picture).astype(float).copy()
    amount = np.asarray(share, float).reshape(-1, 1, 1) if np.ndim(share) == 1 else share
    values[..., :3] += (np.array(colour, float) - values[..., :3]) * amount
    values[values[..., 3] == 0] = 0

    return Image.fromarray(values.round().astype(np.uint8), 'RGBA')


def finished(frames, colours=16):
    return capped([cleaned(frame) for frame in frames], colours)
