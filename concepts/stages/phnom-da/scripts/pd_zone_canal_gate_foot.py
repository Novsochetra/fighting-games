"""The old water gate's feet in the flood: bricks fallen in heaps at each pier, reeds rooted among them, the
wet band and the flood's old line, foam where the water breaks, and the gate's own colours lying torn on the
water in front of it."""
import numpy as np

from pd_back_water_fields import tones
from pd_fx_tools import wavy
from pd_zone_canal_drowned import on_silt
from pd_zone_canal_gate_bricks import HEIGHT, LINE, WIDTH
from pd_zone_canal_plants import fern, reeds, taro
from pd_zone_canal_wet import SILT, broken

BLOCK = tones('3c3034', '64505a', '8a7074', 'ab9290', 'c8b8aa')
MOSS = tones('38482f', '56693d')
# blocks at the piers' feet: left column counted from the kerb's end, rows over the water, wide, tall, sinks
# to the right by so many rows
HEAPS = [(-10, 7, 12, 7, 1), (-3, 12, 9, 6, 0), (-19, 3, 11, 3, 0), (-1, 5, 9, 5, 0), (27, 5, 10, 5, 1), (66, 6, 11, 6, 0),
         (98, 9, 12, 6, 1), (109, 5, 11, 5, 0), (102, 4, 8, 4, 0), (133, 7, 11, 7, -1), (124, 3, 10, 3, 0), (169, 9, 11, 6, 0),
         (177, 5, 12, 5, 1), (171, 4, 8, 4, 0)]
# what has rooted among them, no two alike: column, which plant, how tall
ROOTED = [(-13, reeds, 13), (108, fern, 9), (131, taro, 6), (185, reeds, 9)]


def fallen_blocks(pixels, off, chance):
    for left, over, wide, tall, slope in HEAPS:
        block(pixels, (off + left, LINE - over), (wide, tall), slope, chance)


def block(pixels, corner, size, slope, chance):
    """A few bricks still in their mortar: lit along the top and the left end, wet and mossy low down."""
    (x, top), (wide, tall) = corner, size
    for column in range(wide):
        drop = round(slope * column / wide)
        for row in range(tall + 1):
            y = top + row + drop
            if not (0 <= x + column < WIDTH and y < LINE):
                continue

            tone = 4 if row == 0 else 3 if column == 0 else 1 if row >= tall - 1 or column >= wide - 2 else 2
            tone -= chance.random() < 0.18
            tone = 0 if row == 3 and tall > 4 else tone
            pixels[y, x + column] = (*BLOCK[max(tone, 0)], 255)
        if chance.random() < 0.4 and top + drop < LINE:
            pixels[top + drop, x + column] = (*MOSS[1 if column < wide // 2 else 0], 255)


def rooted(pixels, off, chance):
    for x, plant, tall in ROOTED:
        plant(pixels, off + x, LINE - 1, chance, tall)


def in_the_water(pixels):
    wet_band(pixels)
    foot = pixels[LINE - 1, :, 3] > 0
    for x in range(1, WIDTH - 1):
        if foot[max(0, x - 3):x + 4].any() and broken(x, 9):
            pixels[LINE - (0 if foot[x] else 1), x] = (*SILT[3], 235)
    lie_on_the_water(pixels)


def wet_band(pixels):
    """Dark and wet over the water, darkest at it: the wet has climbed further up one brick than the next, and it
    thins out in flecks."""
    solid = pixels[..., 3] > 0
    rows = np.arange(HEIGHT)[:, None]
    climbs = 23 + wavy((1, WIDTH), 11, 1, 811)[0] * 15 + wavy((1, WIDTH), 4, 1, 812)[0] * 5
    over = LINE - rows + wavy((HEIGHT, WIDTH), 4, 1.5, 813) * 3 + wavy((HEIGHT, WIDTH), 9, 5, 814) * 2
    share = np.interp(over / np.maximum(climbs, 8), [0, 0.15, 0.4, 0.7, 1], [0.56, 0.66, 0.78, 0.9, 1])
    share = np.round(share * 14) / 14
    band = solid & (rows < LINE)
    pixels[band, :3] = (pixels[band, :3] * (share[band][:, None] * (0.98, 1, 1.03))).astype(np.uint8)

    slime = band & (over < climbs * 0.9) & (wavy((HEIGHT, WIDTH), 9, 3, 815) > 0.42)
    pixels[slime, :3] = (pixels[slime, :3] * 0.55 + np.array((78, 92, 50)) * 0.4).astype(np.uint8)

    tide = LINE - 13 + np.round(2.2 * np.sin(np.arange(WIDTH) / 7) + 1.2 * np.sin(np.arange(WIDTH) / 2.6)).astype(int)
    for x in range(WIDTH):
        if solid[tide[x], x] and broken(x, 71):
            pixels[tide[x], x, :3] = (146, 136, 118)


def lie_on_the_water(pixels):
    """Each row of the water shows a row of the gate over it, torn into strokes that thin and drift apart."""
    dry = pixels[:LINE].copy()
    for down in range(1, HEIGHT - LINE):
        source = dry[LINE - 2 - down * 2]
        shown = on_silt(source)
        slip = round(1.3 * np.sin(down * 1.7))
        for x in range(2, WIDTH - 2):
            if source[x + slip, 3] and not pixels[LINE + down, x, 3] and (broken(x + down * 13, 40 + down) or down % 3):
                pixels[LINE + down, x] = (*shown[x + slip], 232 - down * 6)
