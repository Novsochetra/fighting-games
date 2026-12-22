"""The Laterite Cut's roots: the fig's, over the knoll's lip and down its face into the flood, the curtain of
thin ones under the second bench, and the plate torn up with the fallen trunk. Columns are offsets in the zone, rows rows of
the screen."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_kit import picture_of, rgba
from pd_kit_matter import ramp
from pd_rides_limb import limb
from pd_zone_cut_flames import warm_rim
from pd_zone_cut_ground import over

# the fig's own bark, a step into the shade of the knoll
FIG = ramp('#24151a', '#432a26', '#654436', '#87644a', '#a88763', '#c6ab84')
THREAD = ramp('#1e1216', '#38241f', '#5a4030', '#80604a', '#a8866a')

# `[x, row, half width]` along each root, the thickest first: none of them forks into a pair of legs
ROOT_BOX = (420, 480, 98, 188)
WAYS = [([(423, 105, 1.9), (430, 104, 1.8), (435, 107, 1.7), (437, 116, 1.6), (434, 127, 1.5), (437, 138, 1.4), (443, 148, 1.3),
          (444, 160, 1.1), (448, 172, 0.9), (448, 187, 0.7)], 3.2),
        ([(428, 104, 1.3), (438, 103.6, 1.2), (443, 106, 1.1), (445, 115, 1.0), (443, 124, 0.9), (446, 132, 0.8), (453, 139, 0.8),
          (457, 147, 0.7), (456, 158, 0.6)], 2.7),
        ([(436, 134, 0.9), (433, 143, 0.8), (434, 154, 0.7), (431, 163, 0.6)], 2.5),
        ([(443, 152, 0.8), (438, 161, 0.7), (438, 171, 0.6), (435, 180, 0.5)], 2.6),
        ([(447, 170, 0.7), (453, 176, 0.6), (455, 187, 0.5)], 2.4)]

# the forge's fire, beside them in the knoll
HEARTH = (418 - ROOT_BOX[0], 148 - ROOT_BOX[2])

CURTAIN_BOX = (500, 540, 146, 184)


def toned(tones, colours):
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)

    return np.dstack([colours[steps], solid * 255.0])


def cast(pixels, reach=1):
    """Its shade on the stone to its lower right."""
    solid = pixels[..., 3] > 0
    under = np.zeros_like(solid)
    under[1:, reach:] = solid[:-1, :-reach]
    pixels[under & ~solid] = (26, 10, 14, 120)

    return pixels


def fig_root():
    """`cut-fig-root`: from the fig's foot along the knoll's top, over its lip and down its face, parting
    as it goes; its last rows stand in the flood."""
    left, right, top, foot = ROOT_BOX
    tones = np.full((foot - top, right - left), np.nan)
    for i, (points, base) in reversed(list(enumerate(WAYS))):
        limb(tones, [(x - left, row - top, half) for x, row, half in points], base, 20 + i)
    tones[:, 0:2] = np.nan

    rooted = picture_of(toned(tones, FIG))

    return picture_of(cast(rgba(warm_rim(rooted, HEARTH, 34, strength=0.8))))


def curtain():
    """`cut-root-curtain`: roots as thin as string out of the bench's underside, each its own length, half of
    them down to the flood; two bundles of them and gaps between."""
    left, right, top, foot = CURTAIN_BOX
    rng = np.random.default_rng(11)
    tones = np.full((foot - top, right - left), np.nan)
    for at, long, base in ((2, 25, 1.4), (4, 33, 2.6), (6, 37, 1.8), (9, 21, 2.8), (10, 34, 1.3), (17, 27, 2.2), (19, 18, 1.2),
                           (25, 35, 2.0), (27, 37, 3.0), (29, 29, 1.4), (32, 37, 2.2), (35, 20, 2.6)):
        x, lean = float(at), rng.uniform(-0.05, 0.09)
        for row in range(long):
            x += lean + rng.normal(0, 0.16)
            share = row / long
            column = int(np.clip(round(x), 0, right - left - 2))
            tones[row, column] = base + 0.8 * (rng.random() < 0.25) - 0.7 * share
            if share < 0.45 and at % 3 != 1:
                tones[row, column + 1] = base - 1.2

    return picture_of(toned(tones, THREAD))


# the fallen trunk's torn root plate, over the soft end of its painting: the bark flares into broken roots of
# all lengths round the clod they tore out, one of them down on the pillar the trunk rests on
PLATE_BOX = (262, 306, 96, 150)
PLATE = [([(304, 131, 7.5), (296, 130, 7.6), (290, 129, 7.4), (285, 128, 6.4)], 2.9),
         ([(296, 125, 3.4), (290, 119, 3.0), (287, 111, 2.2), (281, 106, 1.5), (279, 100, 0.9)], 3.4),
         ([(293, 135, 3.4), (287, 140, 2.8), (280, 142, 2.2), (274, 141.5, 1.6)], 2.4),
         ([(288, 122, 2.2), (281, 118, 1.7), (278, 114, 1.0)], 3.2),
         ([(286, 131, 1.6), (277, 129, 1.4), (269, 131, 1.0), (265, 136, 0.7)], 2.9),
         ([(289, 115, 1.4), (292, 108, 1.1), (291, 103, 0.7)], 3.0)]
CLOD = (281, 129, 9, 13)
EARTH = ramp('#1d1012', '#371a18', '#54261d', '#743622', '#8f4a2c')
WOODEN = ramp('#1a1214', '#35261f', '#54402f', '#745a41', '#957857', '#b69a74')


def outlined(tones):
    """A dark line round the piece where it stands before the air, none along its lit upper left."""
    solid = ~np.isnan(tones)
    padded = np.pad(solid, 1)
    open_below = ~padded[2:, 1:-1] | ~padded[1:-1, 2:]
    tones[solid & open_below] = 0
    open_above = ~padded[:-2, 1:-1] | ~padded[1:-1, :-2]
    tones[solid & open_above & ~open_below] += 1

    return tones


def clod():
    """The earth still held between the roots: a lump of it, lit on its upper left, crumbling at its edge."""
    left, right, top, foot = PLATE_BOX
    middle, row, wide, tall = CLOD
    down, across = np.mgrid[top:foot, left:right]
    lump = wavy(down.shape, 5, 5, 8) * 0.3
    away = np.hypot((across - middle) / wide, (down - row) / tall) + lump
    tones = 2.1 - (across - middle) / wide * 0.8 - (down - row) / tall * 1.1 + wavy(down.shape, 3, 2.4, 9) * 0.9

    return toned(np.where(away < 1, np.where(away > 0.86, 0.4, tones), np.nan), EARTH)


def root_plate():
    """`cut-trunk-roots`: faded into the painted bark over its last eight columns, pixel by pixel."""
    left, right, top, foot = PLATE_BOX
    tones = np.full((foot - top, right - left), np.nan)
    for i, (points, base) in list(enumerate(PLATE))[::-1]:
        own = np.full(tones.shape, np.nan)
        limb(own, [(x - left, row - top, half) for x, row, half in points], base, 40 + i)
        own = outlined(own) if i else own
        tones = np.where(np.isnan(own), tones, own)
    rng = np.random.default_rng(3)
    for step, column in enumerate(range(right - left - 14, right - left)):
        tones[rng.random(foot - top) < (step + 1) / 13, column] = np.nan

    return picture_of(over(clod(), toned(tones, WOODEN)))


def growth():
    return {'cut-fig-root': fig_root(), 'cut-root-curtain': curtain(), 'cut-trunk-roots': root_plate()}
