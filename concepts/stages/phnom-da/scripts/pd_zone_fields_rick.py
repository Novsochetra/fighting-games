"""The hay rick on the knoll: its dome in the day's shaft and its foot rain-soaked, dark and cool, so who
fights before it is seen; one outline all round it, and its foot lost in spilt straw and grass."""
import numpy as np

from pd_art import labelled
from pd_dress_water_motion import shadowed
from pd_kit_fields import GRASS
from pd_kit_matter import noise
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_warm import read, skylit

SOAKED = np.array((66, 64, 52), float)
STRAW = ((206, 188, 130), (160, 142, 92), (112, 100, 68), (70, 64, 46))
EDGE = (42, 36, 28)
SIDE = 5
# the first soaked row, over which rows it gets as dark as it comes, and how dark that is
DRY, OVER, MOST = 23, 16, 0.86
# tufts of the knoll's grass before its foot: [column, blades, how tall]
TUFTS = ((8, 5, 6), (21, 4, 4), (37, 5, 5), (52, 5, 7))


def soaked(pixels):
    """Dark from its foot up in four uneven steps, each lock of straw as far as it drank."""
    out = pixels.astype(float)
    height, width = out.shape[:2]
    ragged = (noise((max(width, 32), 16), (3, 16), 231)[0, :width] * 3.2).round()
    share = np.clip((np.arange(height)[:, None] + ragged[None] - DRY) / OVER, 0, 1)
    share = np.ceil(share * 4) / 4 * MOST
    grey = out[..., :3].mean(-1, keepdims=True)
    out[..., :3] += (SOAKED * (0.3 + grey / 165) - out[..., :3]) * (share * (out[..., 3] > 200))[..., None]

    return np.clip(out, 0, 255).round().astype(np.uint8)


def spilt(out, foot):
    """What fell from it: a low uneven drift of straw along its foot, darker the lower, with single stalks
    lying out of it to both sides."""
    solid = np.flatnonzero(out[..., 3].any(0))
    first, last = solid.min(), solid.max()
    drift = noise((128, 16), (5, 16), 233)[0]
    for x in range(first - 2, last + 3):
        ends = min(x - first + 3, last + 3 - x)
        tall = int(np.clip(round(2.6 + drift[x] * 2.2), 2, 5)) if ends > 3 else 1
        # no daylight between the straw's hem and what fell from it
        hem = np.flatnonzero(out[:foot - tall, x, 3])
        if len(hem) and ends > 5:
            out[hem[-1] + 1:foot - tall, x] = (*STRAW[3], 255)
        for row in range(foot - tall, foot):
            down = row - foot + tall
            tone = 1 if down == 0 and drift[x] > 0 else 2 if down < 2 else 3
            out[row, x] = (*STRAW[tone], 255)
    random = np.random.default_rng(234)
    for start in (*range(first - 4, first + 9, 4), *range(last - 9, last + 3, 4), 24, 33, 44):
        long, lean = int(random.integers(4, 8)), random.choice((-0.5, 0.35, 0.5))
        for step in range(long):
            x, row = start + step, round(foot - 1 - abs(lean) * (step if lean > 0 else long - step))
            if 0 <= x < out.shape[1]:
                out[row, x] = (*STRAW[0 if step % 4 else 1], 255)

    return out


def ringed_whole(out):
    """One dark line round it all but the loose wisps of its crown."""
    solid = out[..., 3] > 200
    padded = np.pad(solid, 1)
    beside = padded[:-2, 1:-1] | padded[2:, 1:-1] | padded[1:-1, :-2] | padded[1:-1, 2:]
    dark = np.pad(solid & (out[..., :3].max(-1) < 50), 1)
    inked = dark[:-2, 1:-1] | dark[2:, 1:-1] | dark[1:-1, :-2] | dark[1:-1, 2:]
    ring = beside & ~solid & ~inked
    rows = np.arange(out.shape[0])[:, None]
    out[ring & (rows > 8)] = (*EDGE, 255)

    return out


def whole(solid):
    """The rick alone, without the stalks that stand off its sides by themselves."""
    labels, count = labelled(solid)
    sizes = [(labels == label).sum() for label in range(1, count + 1)]
    kept = labels == 1 + int(np.argmax(sizes))
    padded = np.pad(kept, 1)
    beside = sum(padded[1 + dy:padded.shape[0] - 1 + dy, 1 + dx:padded.shape[1] - 1 + dx].astype(int) for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)))
    rows = np.arange(solid.shape[0])[:, None]

    return kept & ((beside > 1) | (rows < 12))


def tufted(out, foot):
    random = np.random.default_rng(236)
    for middle, blades, tall in TUFTS:
        for blade in range(blades):
            root = middle + (blade - blades // 2) * 1.6
            lean, high = (blade - (blades - 1) / 2) * 0.32, int(tall * random.uniform(0.6, 1)) + 1
            for step in range(high):
                x = round(root + lean * step)
                if 0 <= x < out.shape[1]:
                    out[foot - 1 - step, x] = (*GRASS[min(5, 1 + round(step * 3.6 / high))].round().astype(int), 255)

    return out


def rick():
    art = soaked(np.asarray(skylit(picture(read('hide-rick')), 0.4)))
    solid = whole(art[..., 3] > 200)
    rows = np.flatnonzero(solid.any(1))
    top, foot = rows.min(), rows.max() + 1
    out = blank(art.shape[1] + 2 * SIDE, foot - top + 2)
    body = art[top:foot].copy()
    body[~solid[top:foot]] = 0
    out[2:, SIDE:-SIDE] = body
    foot = out.shape[0]
    out = tufted(spilt(ringed_whole(out), foot), foot)

    return shadowed(picture(out))


def rick_pieces():
    return {'fields-rick': rick()}
