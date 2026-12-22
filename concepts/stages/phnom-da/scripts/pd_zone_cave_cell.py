"""The old cell, cut into an outcrop that stands on the cell floor: one piece on the road's own plane,
so the boulder, its candles and the floor it stands on never slide apart."""
import numpy as np

from pd_hill_cave import cave_shrine
from pd_hill_kit import canvas, dithered, fewer_colours, picture_of, rgba
from pd_kit_matter import noise, ramp
from pd_zone_cave_hermit import hermitage
from pd_zone_cave_rock import NEAR, crown, line, ragged, rock

HEIGHT = 216
# the outcrop's top as (column, row); on its right it goes up behind the roof's lowest steps
OUTCROP = [(315, 172), (317, 158), (323, 153), (325, 139), (332, 133), (334, 118), (341, 113), (344, 101), (351, 97), (354, 84), (362, 80), (372, 74), (384, 72), (390, 54), (424, 50),
           (432, 38), (458, 34), (464, 12), (482, 8), (486, 0), (512, 0), (515, 24), (524, 28), (527, 62), (520, 70),
           (532, 74), (536, 100), (543, 108), (545, 124), (556, 128), (561, 142), (566, 146), (572, 172)]
# the candles' light in the cell, and the boulder's left edge and top row, all in those columns
CANDLES = (425, 104)
BOULDER = (367, 56)
# old flowstone, dull but where the candles reach it
BUFF = ramp('#3d3840', '#544a43', '#6e6152', '#877760', '#9c8a6e', '#af9d7d')
# the boulder's side turned from the candles: the column it begins at, its stone
FLANK = 87
SIDE = ramp('#33292a', '#4b3d38', '#635146', '#7a6654', '#937e67')
# the piece: the columns it takes and the row its foot goes down to, behind the treads of the sump
SPAN = (314, 578)
FOOT = 172


def outcrop(width):
    level = line(width, OUTCROP)
    inside = (np.arange(width) >= OUTCROP[0][0]) & (np.arange(width) <= OUTCROP[-1][0])
    tops = np.where(inside, ragged(level, 61, 2.6, 9), HEIGHT + 40)
    pixels, _ = rock((width, HEIGHT), tops, np.full(width, FOOT), NEAR, 63, (23, 12), -0.4)
    low = np.where(np.abs(np.gradient(level)) > 1.6, HEIGHT + 40, tops)

    return candle_lit(crown(pixels.astype(float), low, (NEAR[0], BUFF), 64))


def candle_lit(pixels):
    """The rock round the cell takes the colour of its candles."""
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    near = np.clip(1 - np.hypot(x - CANDLES[0], (y - CANDLES[1]) * 1.15) / 96, 0, 1)
    warm = np.floor(near * 7 + dithered(near.shape, 0.5) * 0.4) / 7
    light = pixels[..., :3].mean(-1, keepdims=True) / 110
    pixels[..., :3] += (np.array([214, 128, 62]) * light - pixels[..., :3]) * (warm * 0.62)[..., None]

    return picture_of(pixels)


def relit(boulder):
    """The boulder's far side, which the painting leaves near black, turned out of the cell's light in grey
    brown: its own grain kept, a narrow dark core. The outcrop's stones come in over its edge, or it would
    stand there as round as a ball."""
    pixels = rgba(boulder)
    height, width = pixels.shape[:2]
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    edge = np.array([np.flatnonzero(row > 0).max(initial=0) for row in pixels[..., 3]])[:, None]
    x, y = np.arange(width)[None], np.arange(height)[:, None]
    bite = 6 + noise((height, 8), (11, 8), 68)[0] * 6 + np.sign(noise((height, 8), (5, 8), 69)[0]) * 1.5
    edge = edge - np.round(np.clip(bite, 0, 13) * np.clip((y[:, 0] - 4) / 10, 0, 1)).astype(int)[:, None]
    pixels[(x > edge) & (y > 6), 3] = 0
    into = edge - x
    here = (x >= FLANK + np.round(noise((height, 8), (7, 8), 65)[0] * 1.6)[:, None]) & (pixels[..., 3] > 0) & (into >= 0) & (pixels[..., 1] < pixels[..., 0] * 1.12) & (y > 6)
    core = np.clip(1 - np.abs(into - 8) / 7, 0, 1)
    grain = noise((width, height), (3, 5), 66) * 0.55 + noise((width, height), (9, 7), 67) * 0.5
    tones = 1.75 + np.clip((light - 30) / 26, -0.8, 1.6) + grain - core * 1.5 + np.clip((34 - y) / 26, 0, 1) * 0.8 - np.clip((y - 60) / 24, 0, 1) * 0.7
    pixels[here, :3] = SIDE[np.clip(tones, 0, 4).round().astype(int)][here]
    pixels[here & (into < 1), :3] = SIDE[0] * 0.8

    return picture_of(pixels)


def cell():
    """The outcrop with the cell's boulder in front of it, cut out at its own columns."""
    scene = canvas(SPAN[1] + 8)
    scene.alpha_composite(outcrop(SPAN[1] + 8))
    scene.alpha_composite(relit(cave_shrine()), BOULDER)

    return fewer_colours(picture_of(hermitage(rgba(scene.crop((SPAN[0], 0, SPAN[1], FOOT))))), 60)
