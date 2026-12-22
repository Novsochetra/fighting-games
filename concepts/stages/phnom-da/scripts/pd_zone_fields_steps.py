"""In front of the sluice's recess: the big sandstone blocks the channel is walked out on, each with
its top lit and its face wet and green down to the bed, and the jambs at both ends of the opening
that the lintel rests on."""
import numpy as np

from pd_kit_masonry import pieces_field
from pd_kit_matter import calmed, noise, paint, shaded
from pd_zone_fields_channel import WARM
from pd_zone_fields_kit import MOSS, STONE
from pd_zone_fields_stone import CUT
from pd_zone_fields_tools import blank, picture

# the blocks over the zone's ground, as (left, top, wide, tall) in a picture 96 wide from the
# channel's left end and 40 tall from the higher steps' tops: the plinth, the low step, the high one
BLOCKS = ((0, 0, 16, 18), (0, 18, 16, 22), (48, 16, 16, 24), (64, 0, 18, 16), (82, 0, 14, 16), (64, 16, 32, 24))
WIDE, TALL = 96, 40
EDGE = (40, 44, 38)


def block(wide, tall, seed, lit_left, lit_right):
    """One squared sandstone, its top two rows in the light, its face darker the lower it goes, its
    lit side down the left, a little lighter on the right where the niche's flames reach it."""
    random = np.random.default_rng(seed)
    tones = shaded(pieces_field((wide, tall), [(0, 0, wide, tall)], random, 0.7), {**CUT, 'base': 3.1})[:tall, :wide]
    tones += noise((max(wide, 16), max(tall, 16)), (4, 3), seed)[:tall, :wide] * 0.4
    tones[0] = 5.4
    tones[1] = 4.2
    tones[2:, 0] += 0.9 * lit_left
    tones[2:, -1] -= 1.2 - 0.6 * lit_right
    tones -= np.clip(np.arange(tall)[:, None] - 6, 0, None) * 0.05

    return tones


def wet_face(tones, mark, seed):
    """The water's mark across the steps: under it dark and green, on it a pale line of silt."""
    random = np.random.default_rng(seed)
    tones[mark:] -= 1.0
    for x in np.flatnonzero(~np.isnan(tones[mark])):
        if random.random() < 0.55:
            tones[mark, x] += 1.6

    return tones


def steps():
    tones = np.full((TALL, WIDE), np.nan)
    for i, (left, top, wide, tall) in enumerate(BLOCKS):
        lit_left = left in (0, 48, 64)
        tones[top:top + tall, left:left + wide] = block(wide, tall, 300 + i, lit_left, left >= 64)
    tones = wet_face(tones, 26, 310)
    pixels = paint(calmed(tones), STONE)
    green = (noise((WIDE, TALL), (5, 3), 311) + (np.arange(TALL)[:, None] - 26) / 10 > 0.7) & (pixels[..., 3] > 0)
    pixels[green] = (*MOSS[2].round().astype(int), 255)
    pixels[(np.arange(TALL)[:, None].repeat(WIDE, 1) > 30) & green] = (*MOSS[1].round().astype(int), 255)
    for left, top, wide, tall in BLOCKS:
        pixels[top + 1:top + tall, left + wide - 1] = (*EDGE, 255)
        pixels[top + tall - 1, left:left + wide] = (*EDGE, 255)

    return picture(lit_by_niche(pixels))


def lit_by_niche(pixels, spot=(78, -12), reach=30):
    """The tops nearest the niche take a little of its flame."""
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    near = np.clip(1 - np.hypot(x - spot[0], (y - spot[1]) * 1.2) / reach, 0, 1)[..., None] * 0.5
    rgb = pixels[..., :3].astype(float)
    pixels[..., :3] = np.clip(rgb + (WARM * (0.4 + rgb.mean(-1, keepdims=True) / 255) - rgb) * near, 0, 255).astype(np.uint8)

    return pixels


def jamb(rows, seed, capital=False):
    """Squared stones on end, one over another, each its own length; a wider one on top to carry
    the lintel's end where `capital`."""
    random = np.random.default_rng(seed)
    wide = 11
    boxes, top = [], 0
    while top < rows:
        tall = int(random.integers(7, 13))
        boxes.append((0, top, wide, tall))
        top += tall
    tones = shaded(pieces_field((wide, rows), boxes, random, 0.6), {**CUT, 'base': 3.3})[:rows]
    tones[:, 0] += 1.1
    tones[:, 1] += 0.4
    tones[:, -1] -= 1.4
    tones[:, -2] -= 0.6
    shaft = paint(calmed(tones), STONE)
    if not capital:
        return shaft

    out = blank(wide + 4, rows)
    out[:, 2:2 + wide] = shaft
    head = np.full((4, wide + 4), 3.6)
    head[0] = 5
    head[-1] = 1.0
    out[:4] = paint(head, STONE)

    return out


# an offering lamp's own small flame, four beats of it: a white heart, a gold body, an orange tip that leans
WICK = ((255, 246, 214), (252, 206, 104), (232, 132, 48))
WICK_BEATS = ((0, 5), (1, 6), (0, 4), (-1, 5))


def wick(lean, tall):
    out = blank(3, 7)
    for row in range(tall):
        share = row / max(1, tall - 1)
        column = 1 + (lean if share < 0.4 else 0)
        out[6 - row, column] = (*WICK[0 if share > 0.55 else 1 if share > 0.25 else 2][::1], 255)
    out[6, 1] = (*WICK[1], 255)
    out[5, 0] = (*WICK[2], 150)
    out[5, 2] = (*WICK[2], 150)

    return picture(out)


# the keeper's lamp burns oil on a thick wick: each beat's rows from its tip down, as (first column, tones)
LAMP_BEATS = (
    ((2, '2'), (2, '1'), (1, '21'), (1, '102'), (1, '101'), (0, '21012'), (1, '101'), (2, '1')),
    ((3, '2'), (2, '21'), (2, '1'), (1, '211'), (1, '1012'), (0, '21012'), (1, '101'), (2, '1')),
    ((0, ''), (2, '2'), (2, '1'), (1, '212'), (1, '101'), (0, '21012'), (1, '101'), (2, '1')),
    ((1, '2'), (1, '12'), (2, '1'), (1, '112'), (0, '2101'), (0, '21012'), (1, '101'), (2, '1')),
)


def lamp_flame(rows):
    out = blank(5, len(rows))
    for row, (start, tones) in enumerate(rows):
        for step, tone in enumerate(tones):
            out[row, start + step] = (*WICK[int(tone)], 255)

    return picture(out)


def step_pieces():
    from pd_zone_fields_channel import recess

    wicks = {
        **{f'fields-wick-{i}': wick(*beat) for i, beat in enumerate(WICK_BEATS)},
        **{f'fields-lamp-flame-{i}': lamp_flame(rows) for i, rows in enumerate(LAMP_BEATS)},
    }

    right = jamb(34, 321, capital=True)
    left = jamb(48, 320)

    return {**wicks, 'fields-steps': steps(), 'fields-jamb-l': picture(left), 'fields-jamb-r': picture(right), 'fields-recess': recess()}
