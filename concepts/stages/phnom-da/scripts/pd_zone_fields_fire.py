"""The raiders' fire on the levee, and the sluice's water. The fire's hearth is drawn here: a ring of
field stones, logs burnt through, ash; its flames are the effects' own, laid over it. The falls are
the effects' streams turned to the flood's silt: ochre in their body, pewter where a streak catches the sky."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, graded
from pd_kit_matter import noise
from pd_zone_fields_tools import blank, picture

STONES = ((178, 176, 162), (140, 140, 128), (104, 104, 96), (70, 70, 66), (46, 46, 44))
LOG = ((116, 92, 66), (82, 64, 48), (52, 42, 34), (30, 26, 24))
EMBER = ((255, 214, 120), (236, 128, 52), (168, 62, 30))
ASH = ((196, 188, 168), (150, 144, 128))
# from the flood's own ochre to the sky's light on it
SILT = np.array(((122, 103, 72), (150, 131, 96), (180, 167, 136), (207, 204, 186), (234, 235, 224)), float)


def stone(out, left, foot, wide, tall):
    for y in range(tall):
        for x in range(wide):
            inside = ((x - (wide - 1) / 2) / (wide / 2)) ** 2 + ((y - tall + 0.5) / tall) ** 2
            if inside <= 1.05:
                lit = 1.6 - 1.4 * x / wide - 1.6 * y / tall
                out[foot - tall + y, left + x] = (*STONES[int(np.clip(round(2 - lit), 0, 4))], 255)

    return out


def log(out, start, end, wide=3):
    steps = max(abs(end[0] - start[0]), abs(end[1] - start[1])) + 1
    for share in np.linspace(0, 1, steps):
        x = round(start[0] + (end[0] - start[0]) * share)
        y = round(start[1] + (end[1] - start[1]) * share)
        for i in range(wide):
            burnt = 0.3 < share < 0.7
            out[y + i, x] = (*(EMBER[1] if burnt and i == 1 and x % 3 else LOG[min(3, i + burnt)]), 255)

    return out


def hearth():
    """30 across, a small ring of stones: the flames stand on its middle, row 7."""
    out = blank(30, 11)
    out[8:10, 4:26] = (*ASH[1], 255)
    out[7, 7:23] = (*ASH[0], 255)
    out = log(out, (5, 5), (20, 7), 2)
    out = log(out, (25, 4), (10, 7), 2)
    out[6:8, 12:18] = (*EMBER[2], 255)
    out[6, 13:17] = (*EMBER[0], 255)
    for left, wide, tall in ((0, 6, 6), (5, 5, 4), (20, 5, 4), (24, 6, 6)):
        out = stone(out, left, 10, wide, tall)
    out[10, 2:28] = (30, 28, 26, 110)

    return picture(out)


def falling(width, height, seed):
    """One tile of a fall that runs down over itself: threads of water a pixel or two wide, each long
    and tapering, ochre where the fall is thick and pewter where it is torn; its edges let go."""
    size = (max(width, 16), height)
    fine = noise(size, (1.6, 13), seed)[:, :width] + 0.7 * noise(size, (1.2, 7), seed + 1)[:, :width]
    body = noise(size, (6, 24), seed + 2)[:, :width]
    x = np.arange(width)
    edge = np.minimum(x, width - 1 - x)[None]
    tones = 1.75 + fine * 1.45 + body * 0.7 + np.clip(4 - edge, 0, None) * 0.35
    torn = (edge < 1 + (noise(size, (2, 5), seed + 3)[:, :width] + 0.7) * 1.7) & (edge < 4)
    out = np.zeros((height, width, 4), np.uint8)
    out[..., :3] = SILT[np.clip(np.round(tones), 0, len(SILT) - 1).astype(int)]
    out[..., 3] = np.where(torn, 0, 255)

    return picture(out)


def ring(out, row, half, beat):
    """A ripple spreading out on the flood from the fall's foot, broken where it catches no light."""
    width = out.shape[1]
    for x in range(width):
        far = abs(x - width / 2)
        if half - 9 < far <= half and (x + beat) % 5:
            lift = 1 if far > half - 3 else 0
            out[row - lift, x] = (226, 220, 196, 150 - beat * 25)

    return out


def foamed(beat, froth_name, width):
    """The fall's foot: its froth, a low mist drifting right and rings going out on the water. The
    water's line is row 20."""
    height = 24
    out = Image.new('RGBA', (width, height))
    mist = np.zeros((height, width, 4), np.uint8)
    cloud = noise((width, 32), (9, 5), 40)[:height] + np.linspace(-1.2, 0.6, height)[:, None]
    drift = np.roll(cloud, beat * 2, axis=1)
    mist[..., :3] = (214, 210, 192)
    mist[..., 3] = np.clip((drift - 0.2) * 120, 0, 90).astype(np.uint8)
    mist[21:] = 0
    out.alpha_composite(Image.fromarray(mist))
    # the effects' cream goes to the sky's own pewter
    froth = graded(Image.open(BACKDROPS / f'fx/{froth_name}-{beat}.png').convert('RGBA'), (0.95, 0.985, 1.03), 0.55)
    out.alpha_composite(froth, ((width - froth.width) // 2, 21 - froth.height))
    pixels = np.asarray(out).copy()
    pixels = ring(pixels, 21, width * 3 // 8 + beat * 3, beat)

    return picture(pixels)


def run_out(beat, wide=27):
    """The water on the culvert's floor, where it comes out of the dark over its sill: pewter strokes that
    draw in to the middle, where it goes over."""
    out = blank(wide, 4)
    for row, (step, long) in enumerate(((9, 4), (7, 3), (8, 5), (6, 3))):
        for x in range(wide):
            side = -1 if x < wide // 2 else 1
            place = (abs(x - wide // 2) + beat * step // 4 + row * 3) % step
            if place < long and (row > 0 or abs(x - wide // 2) < 11):
                out[row, x] = (*SILT[(4, 3, 2, 3)[row] - (side > 0)].astype(int), (150, 215, 235, 190)[row])

    return picture(out)


# each fall's width, the froth its foot takes, and how wide its mist and rings spread; the thin sheet over
# the channel's lip takes the narrow one's
FALLS = ((32, 'froth-52', 80), (24, 'froth-30', 60), (16, 'froth-20', 40))
SHEET = 20


def fire_pieces():
    out = {'fields-hearth': hearth(), f'fields-fall-{SHEET}-0': falling(SHEET, 48, 700 + SHEET)}
    for wide, froth, spread in FALLS:
        out[f'fields-fall-{wide}-0'] = falling(wide, 48, 700 + wide)
        out.update({f'fields-foam-{wide}-{beat}': foamed(beat, froth, spread) for beat in range(4)})
    out.update({f'fields-run-{beat}': run_out(beat) for beat in range(4)})

    return out
