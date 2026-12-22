"""The storm's cloud that the roped stage goes up through, more than a screen of it: `under` is its torn slate belly, near and
quick, that comes down over the terraces' sky; `over` is its upper side, whose heads stand in the low sun of the court's sky."""
import numpy as np

from pd_art import labelled
from pd_kit_matter import noise, ramp
from pd_rides_matter import lay_matter
from pd_rides_stage_banks import banks

# from the light the terraces are left in to the court's: each a ramp from a belly's shade to a lit rim
SLATE = ramp('#4c5a63', '#5d6c74', '#728087', '#8d979a', '#aeb2ac', '#d3d0bd')
PEWTER = ramp('#56626c', '#6c767d', '#878c8d', '#a8a69a', '#cbc2a6', '#ebdfb8')
STRAW = ramp('#666c76', '#858384', '#a99c8a', '#cdb78d', '#ebd49a', '#fbeebc')
GOLD = ramp('#6d6f7c', '#97877f', '#c69f74', '#e5bd76', '#f7da90', '#fff2c0')


def coloured(tones, stops):
    """The ramps by height: `stops` is (row, ramp), and between two of them the colours go over in four even steps."""
    height, width = tones.shape
    solid = ~np.isnan(tones)
    out = np.zeros((height, width, 4), np.uint8)
    rows = np.arange(height)[:, None] + noise((width, height), (60, 14), 5) * 9
    for (first, before), (last, after) in zip(stops, stops[1:]):
        share = np.round(np.clip((rows - first) / (last - first), 0, 1) * 4) / 4
        here = solid & (rows >= first)
        for step in np.unique(share):
            lay_matter(out, tones, before + (after - before) * step, here & (share == step))

    return out


def torn(tones, from_row, seed):
    """Its lower side: bellies that sag, with rags that hold to them. What hangs apart is `scud`'s."""
    height, width = tones.shape
    size = (width, height)
    row = np.mgrid[0:height, 0:width][0].astype(float)
    hangs = noise(size, (92, height), seed)[:1] * 12 + noise(size, (31, height), seed + 1)[:1] * 7
    past = row - from_row - hangs - noise(size, (12, 5), seed + 2) * 5
    rags = noise(size, (44, 7), seed + 3) + noise(size, (13, 3), seed + 4) * 0.5 - past / 40
    out = np.where((past > 0) & (rags < 0.16), np.nan, tones)
    parts, _ = labelled(~np.isnan(out))
    out[parts != np.bincount(parts[parts > 0]).argmax()] = np.nan
    # the last rows of the belly catch the low light, as the storm's do in the terraces' sky
    rim = ~np.isnan(out) & np.isnan(np.roll(out, -1, axis=0)) & (past > -9)
    out[rim] = np.maximum(out[rim], 2.6)

    return out


def scud(picture, from_row, seed):
    """Thin shreds the wind draws off the belly: the sky is seen through them, in two even strengths."""
    height, width = picture.shape[:2]
    down = np.clip((np.arange(height)[:, None] - from_row) / (height - from_row), 0, 1)
    share = noise((width, height), (58, 9), seed) * 0.6 + noise((width, height), (17, 4), seed + 1) * 0.35
    share = (share + 0.42) * np.where(down > 0, (1 - down) ** 0.8, 0)
    share *= np.clip((width - 44 - np.arange(width)) / 40, 0, 1)
    step = np.clip(np.floor(share * 5), 0, 2)
    here = (picture[..., 3] == 0) & (step > 0)
    picture[here, :3] = SLATE[3]
    picture[here, 3] = (step[here] * 58).astype(np.uint8)

    return picture


def rounded(tones, seed, reach=30):
    """Its right end goes in front of the wall: round heads one under another, turned from the sun."""
    height, width = tones.shape
    rng = np.random.default_rng(seed)
    rows, ends, row = np.arange(height), np.full(height, width - reach * 2.0), -4.0
    while row < height + reach:
        half = reach * rng.uniform(0.4, 1.0)
        out = np.sqrt(np.clip(1 - ((rows - row) / half) ** 2, 0, 1)) * half
        ends = np.maximum(ends, np.where(out > 0, width - reach - half * 0.6 + rng.uniform(-9, 7) + out, 0))
        row += half * rng.uniform(0.8, 1.3)
    column = np.arange(width)[None] + noise((width, height), (9, 6), seed + 1) * 2.4
    past = column - np.minimum(ends, width - 1)[:, None]
    tones -= np.clip(1 + past / 16, 0, 1) * 1.3
    tones[past > 0] = np.nan

    return tones


def over(wide, seed=58):
    """Its upper side, seen as he comes out of it: as deep as the storm's belly leaves of it in front."""
    size = (wide, 82)
    tones = banks(size, [(20, 13, 2.6), (40, 20, 2.3), (64, 23, 2.0)], seed)

    return coloured(rounded(tones, seed + 2), [(0, GOLD), (28, GOLD), (82, STRAW)])


def under(wide, seed=83):
    size = (wide, 276)
    rows = [(20, 17, 2.5), (44, 22, 2.2), (76, 26, 2.0), (112, 27, 1.7), (150, 29, 1.4), (188, 28, 1.1), (214, 24, 0.9)]
    tones = rounded(torn(banks(size, rows, seed), 236, seed), seed + 2, 36)

    picture = coloured(tones, [(0, STRAW), (22, STRAW), (84, PEWTER), (140, SLATE), (250, SLATE - 8), (276, SLATE)])

    return scud(picture, 214, seed + 7)


def veil(wide, tall, seed=31):
    """Thin mist blown across before the eye as he goes through: long level wisps in three even strengths."""
    size = (wide, tall)
    row = np.arange(tall)[:, None]
    share = noise(size, (120, 26), seed) * 0.6 + noise(size, (44, 7), seed + 1) * 0.5
    share = (share + 0.35) * np.sin(np.pi * np.clip(row / tall, 0, 1)) ** 0.7
    step = np.clip(np.floor(share * 4.4), 0, 3)
    out = np.zeros((tall, wide, 4), np.uint8)
    out[..., :3] = PEWTER[4]
    out[..., 3] = (step * 38).astype(np.uint8)

    return out
