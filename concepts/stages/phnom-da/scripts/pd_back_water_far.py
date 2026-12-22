"""What stands at the far edge of the water: hills, belts of trees, sugar palms, hamlets, and the
hill with its one tower, all in the few pale colours the air leaves them."""
from functools import lru_cache

import numpy as np
from PIL import Image, ImageOps

from pd_art import grown, trimmed
from pd_back_water_kit import fixed_painting, picture_of, pixels_of, ramped, without_crumbs
from pd_back_water_land import blank
from pd_back_water_pieces import RAW_WIDTH, thing

# single palm crowns in the far paintings: left, top, right, bottom in the painting's pixels
CROWNS = [
    ('fields-far-r2b', (232, 456, 304, 546)),
    ('fields-far-r2b', (508, 422, 582, 506)),
    ('fields-far-r2b', (1166, 430, 1240, 514)),
    ('canal-far', (92, 324, 176, 420)),
    ('canal-far', (194, 334, 276, 434)),
    ('canal-far', (300, 342, 380, 440)),
    ('canal-far', (400, 318, 484, 416)),
    ('canal-far', (504, 334, 586, 430)),
]


@lru_cache(maxsize=None)
def crown(which, across):
    """A palm's crown about `across` pixels wide."""
    name, (left, top, right, bottom) = CROWNS[which]
    width = round(across * RAW_WIDTH / (right - left - 6))
    scale = width / RAW_WIDTH
    box = [round(edge * scale) for edge in (left, top, right, bottom)]
    pixels = pixels_of(fixed_painting(name, width).crop(box))
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    dark = (pixels[..., 3] > 0) & (light < 104)
    pixels[~(~grown(~grown(dark, 1), 1) | dark)] = 0

    return trimmed(without_crumbs(picture_of(pixels), 6))


def sugar_palm(which, across, tall, ramp, lean=0):
    """A crown on a trunk `tall` rows high in all, bent `lean` columns to the right."""
    head = ramped(crown(which, across), ramp)
    out = np.zeros((tall, head.width + abs(lean) + 2, 4), np.uint8)
    middle = head.width // 2 + max(-lean, 0)
    from_row = round(head.height * 0.6)
    for y in range(from_row, tall):
        share = (y - from_row) / max(tall - from_row, 1)
        x = middle + round(lean * (1 - share) ** 2)
        out[y, x] = (*ramp[1], 255)
        if across > 13 and y > tall - 9:
            out[y, x + 1] = (*ramp[0], 255)

    picture = Image.fromarray(out)
    picture.alpha_composite(head, (max(-lean, 0) + lean if lean > 0 else 0, 0))

    return trimmed(picture)


def ridge(width, crest, swing, tones, foot, seed, leafy=0):
    """Hills from edge to edge. `crest` is their middle row, `swing` how far they rise and fall;
    slopes that face the light, on the left, take the first tone, the others the second."""
    chance = np.random.default_rng(seed)
    along = np.arange(width + 1)
    waves = sum(share * np.sin(along * turn + chance.uniform(0, 6.3))
                for share, turn in ((0.62, 0.021), (0.34, 0.047), (0.16, 0.103)))
    rows = crest - swing * waves + np.repeat(chance.integers(0, 2, width // 3 + 1), 3)[:width + 1]
    rows = rows - np.repeat(chance.integers(0, leafy + 1, width // 4 + 1), 4)[:width + 1]
    slope = np.convolve(np.diff(rows), np.ones(9) / 9, 'same')

    out = np.zeros((foot, width, 4), np.uint8)
    for x in range(width):
        top = int(round(rows[x]))
        out[top:foot, x] = (*tones[1], 255)
        lit = int(np.clip(4 - slope[x] * 26, 0, 13)) + int(chance.integers(0, 3))
        out[top:min(top + lit, foot), x, :3] = tones[0]

    return Image.fromarray(out)


# a wood's trees: name, how wide beside the others, how often
WOOD = [('tree', 1, 0.42), ('bamboo', 0.7, 0.24), ('raintree', 1.35, 0.2), ('coconuts', 0.8, 0.08),
        ('palms', 0.7, 0.06)]


def belt(width, foot, ramp, sizes=(16, 26), seed=1, step=9, gaps=()):
    """A wood along the water: whole trees one behind the other, in the air's few tones, its foot
    closed. `gaps` are the stretches [from, to] it leaves open."""
    chance = np.random.default_rng(seed)
    out = blank(width)
    x = -12
    while x < width:
        if not any(start <= x <= end for start, end in gaps):
            name, share, _ = WOOD[chance.choice(len(WOOD), p=[each[2] for each in WOOD])]
            tree = thing(name, round(chance.integers(*sizes) // 3 * 3 * share))
            out.paste(tree, (x, foot - tree.height + int(chance.integers(0, 4))), tree)

        x += int(chance.integers(step // 2, step + 4))

    under = blank(width)
    under.paste(out, (0, 0))
    toned = pixels_of(ramped(under, ramp))
    solid = toned[..., 3] > 0
    toned[foot:] = 0
    brush = np.repeat(chance.integers(2, 6, width // 3 + 1), 3)[:width]
    for column in np.nonzero(solid.any(0))[0]:
        low = toned[foot - brush[column]:foot, column]
        low[low[:, 3] == 0] = (*ramp[1], 255)
        toned[foot - 1, column] = (*ramp[0], 255)

    return picture_of(toned)


def tower(width, ramps):
    """The hill and its tower at that width. `ramps` colours the brick, the red path down from it
    and all the rest, each by its own brightness."""
    # painted lit from the right; this storm's light is on the left
    pixels = pixels_of(ImageOps.mirror(thing('hill', width)))
    red, green = pixels[..., 0].astype(int), pixels[..., 1].astype(int)
    warm = (pixels[..., 3] > 0) & (red > green + 28)
    high = np.arange(len(pixels))[:, None] < len(pixels) * 0.56
    parts = {'brick': warm & high, 'path': warm & ~high, 'stone': ~warm}

    out = Image.new('RGBA', (pixels.shape[1], pixels.shape[0]))
    for name, mine in parts.items():
        part = pixels.copy()
        part[~mine] = 0
        out.alpha_composite(ramped(picture_of(part), ramps[name]))

    return out
