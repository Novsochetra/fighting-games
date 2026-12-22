"""What marks the way up the hoist's shaft: the cave's dripstone columns, the terraces' stone footing
over the roots, the drains the rain comes out of, and one candle niche."""
import numpy as np

import pd_kit_cave as cave_kit
from pd_kit_blocks import pitted
from pd_kit_masonry import courses
from pd_kit_matter import calmed, noise, ramp, shaded

SANDSTONE = ramp('#241d18', '#443a30', '#66594a', '#8a7b66', '#ac9c82', '#ccbd9f', '#e8dcc0')
FOOTING = dict(base=3.0, joint=0.5, joint_tone=0.3, round=0.6, own=0.5, rough=0.5, broad=0.4, edge=0.9, faint=0.5)


def put_tones(picture, tones, colours):
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    picture[solid, :3] = colours[steps[solid]]

    return picture


def column(shaft, tones, across, up, tall, half, seed):
    """Dripstone from roof to floor: wide where it starts and where it lands, banded where it grew."""
    random = np.random.default_rng(seed)
    grain = noise((32, max(tall, 16)), (2.2, 12), seed)
    bands = noise((16, max(tall, 16)), (16, 3), seed + 1)[:, 0]
    middle = shaft.deck + across
    for i in range(tall):
        share = i / tall
        wide = half * (0.34 + 0.66 * abs(share * 2 - 0.9) ** 1.7) + bands[i] * 0.7
        row, sway = shaft.foot - up - tall + i, np.sin(i * 0.05 + seed) * 1.4
        for x in range(int(np.floor(middle + sway - wide)), int(np.ceil(middle + sway + wide)) + 1):
            place = (x + 0.5 - middle - sway) / max(wide, 0.8)
            if abs(place) <= 1:
                tones[row, x] = 3.3 - place * 1.6 + grain[i, x % 32] * 1.1 + bands[i] * 0.5 + random.normal(0, 0.12)
                if place > 1 - 1.3 / max(wide, 1):
                    tones[row, x] = 0.4

    return tones


def between(shaft, solid, across, up):
    """The open rows of a column of the picture round a height: its floor and how tall it is there."""
    here, x = shaft.foot - up, shaft.deck + across
    floor = here + int(np.argmax(solid[here:, x]))
    roof = here - int(np.argmax(solid[here::-1, x]))

    return shaft.foot - floor - 3, floor - roof + 6


def lay_columns(shaft, picture, solid, spots):
    tones = np.full(picture.shape[:2], np.nan)
    for across, up, half, seed in spots:
        floor, tall = between(shaft, solid, across, up)
        column(shaft, tones, across, floor, min(tall, 150), half, seed)
    tones[solid] = np.nan
    cast = ~np.isnan(np.roll(tones, (2, 3), (0, 1))) & np.isnan(tones) & ~solid
    picture[cast, :3] = (picture[cast, :3] * 0.66).astype(np.uint8)

    return put_tones(picture, calmed(tones - 0.7), cave_kit.CREAM)


def lay_footing(shaft, picture, solid, up):
    """Two courses of great sandstone blocks under the brick, the upper a little proud of the lower."""
    talls = (15, 13)
    field = courses((shaft.width, 28), talls, (24, 42), 63, worn=0.8)
    tones = pitted(calmed(shaded(field, FOOTING)), dict(count=90), 5)
    top = shaft.foot - up - 28
    inside = ~solid[top : top + 28]
    tones = np.where(inside, 2.4 + (tones - 3) * 0.6 - 1.1, tones)
    tones[0] = np.where(inside[0], tones[0], 5.6)
    ends = np.zeros_like(inside)
    ends[:, 1:-1] = ~inside[:, 1:-1] & (inside[:, 2:] | inside[:, :-2])
    tones[ends] = 0.4
    out = np.full(picture.shape[:2], np.nan)
    out[top : top + 28] = tones
    shade = picture[top + 28 : top + 33]
    shade[..., :3] = (shade[..., :3] * np.array([0.5, 0.58, 0.68, 0.8, 0.9])[:, None, None]).astype(np.uint8)

    return put_tones(picture, out, SANDSTONE)


def lay_channel(shaft, picture, place, channel):
    """A drain cut through the hill to the shaft, seen along its side: its roof broken along whole stones, the far wall of
    it dim behind, its stone floor wet and worn."""
    left, right, up = channel
    floor = shaft.foot - up
    across = place['x'] - shaft.deck
    gone = (across > left - 14) & (across < right) & (place['y'] > floor - 18 + np.clip(across - left, 0, 999) * 0.07) & (place['y'] < floor + 3)
    gone &= np.arange(len(picture))[:, None] < floor
    gone[:, : shaft.deck + left] = False
    head = gone.copy()
    head[3:] &= ~gone[:-3]
    own = picture[..., :3].astype(float)
    dim = own * np.where(head, 0.2, 0.42)[..., None] + np.array((4, 9, 14))
    picture[gone, :3] = np.clip(dim, 0, 255)[gone].astype(np.uint8)

    random = np.random.default_rng(17)
    tones = np.full(picture.shape[:2], np.nan)
    joints = np.cumsum(random.integers(13, 27, 12))
    for x in range(shaft.deck + left, shaft.deck + right):
        if not gone[floor - 1, x]:
            continue
        along = x - shaft.deck - left
        tones[floor - 2 : floor, x] = (2.2, 3.4)
        tones[floor : floor + 6, x] = np.array((5.0, 3.6, 3.2, 2.8, 2.2, 0.5)) - 1.7 * (along in joints) + random.normal(0, 0.22, 6) - along * 0.008

    return put_tones(picture, tones, SANDSTONE)


def lay_drain(shaft, picture, across, up, wide=20):
    """A sandstone spout let into the brick, dark inside, its lower lip worn by the water."""
    left, top = shaft.deck + across - wide // 2, shaft.foot - up - 18
    tones = np.full(picture.shape[:2], np.nan)
    stone = 3.6 + noise((32, 32), (3, 3), across % 97)[:18, :wide] * 0.7
    stone[0], stone[-1] = 5.6, 0.4
    stone[:, 0], stone[:, -1] = 5.0, 0.4
    stone[4:13, 4 : wide - 4] = 0.0
    stone[13, 4 : wide - 4] = 5.4
    stone[4, 4 : wide - 4] = 0.0
    tones[top : top + 18, left : left + wide] = stone

    return put_tones(picture, tones, SANDSTONE)
