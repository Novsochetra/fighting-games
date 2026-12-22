"""The Laterite Cut's worked faces: the sheer planes of `pd_zone_cut_sawn` for the ramp, the low block and
the end wall, and those split off and never dressed: the camp's and, on the first screen, the bank's, the
gallery's right pier and the one the trunk's crate stands on. Each has a mark of its own (`pd_zone_cut_scars`)."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_kit import HEIGHT, picture_of
from pd_zone_cut_ground import surface
from pd_zone_cut_quarry_marks import freed, weathered
from pd_zone_cut_scars import cuts, drained, split_slab, streaked_green
from pd_zone_cut_sawn import FOOT, GRAVEL, PITS, SAWN, SHADE, cropped, joined, outlined, sawn


def split(span, seed, row):
    """A face split off and never dressed: calm stone in broad level bands, its grain kept off the rows round
    `row`, where a mark of its own goes."""
    left, right = span
    rng = np.random.default_rng(seed)
    wide = right - left
    tops = np.array([surface(x // 16) + GRAVEL for x in range(left, right)])
    top = int(tops.max())
    rows, columns = np.mgrid[0:HEIGHT, 0:wide]
    bands = np.repeat(rng.choice((-0.5, 0, 0.35), HEIGHT // 9 + 1), 9)[:HEIGHT, None]
    tones = 2.9 + bands + wavy((HEIGHT, wide), 9, 6, seed) * 0.8 - (rows - tops[None]) / 60 + (columns < 7) * 0.5
    solid = nicked((rows >= tops[None]) & (rows < FOOT), seed + 2)
    pixels = np.dstack([SAWN[np.clip(np.round(tones), 1, 4).astype(int)], solid * 255.0])
    grained(pixels, rng, (top + 4, row - 4), (row + 7, FOOT - 8))
    outlined(pixels, solid, seed)
    for down, share in enumerate(SHADE):
        pixels[tops + down, np.arange(wide), :3] = SAWN[2] * share
    clear = pixels[row - 3:row + 7].copy()
    pixels = np.asarray(weathered(picture_of(pixels), seed + 6, SAWN, PITS)).astype(float)
    pixels[row - 3:row + 7] = clear

    return picture_of(pixels)


def notched(picture, left, row, count=5):
    """The notches a block is to be split from its bench by, cut at one distance along its brow. Only on the face
    nearest the shear legs."""
    pixels = np.asarray(picture).astype(float)
    for x in range(left, left + count * 4, 4):
        pixels[row:row + 2, x, :3] = SAWN[0]
        pixels[row + 2, x, :3] = SAWN[4]

    return picture_of(pixels)


def toothed(solid, top, seed):
    """The upper end of a face that starts within the rubble: whole stones of the wall still hang over it."""
    rng = np.random.default_rng(seed)
    kept = solid.copy()
    rows, columns = np.mgrid[0:HEIGHT, 0:solid.shape[1]]
    x = int(rng.integers(-2, 3))
    while x < solid.shape[1]:
        wide, tall = rng.uniform(3.5, 6), rng.uniform(3, 9)
        kept &= ((columns - x) / wide) ** 2 + ((rows - top) / tall) ** 2 > 1
        x += round(wide * 1.7)

    # no spike thinner than three pixels is left standing between two of them
    middles = kept & np.roll(kept, 1, axis=1) & np.roll(kept, -1, axis=1)
    whole = middles | np.roll(middles, 1, axis=1) | np.roll(middles, -1, axis=1)
    kept[:top + 10] &= whole[:top + 10]

    return kept


def coursed(pixels, top, seed):
    """Its courses, each a broken joint with the light on the stone under it, and one shorter lift."""
    rng = np.random.default_rng(seed)
    wide = pixels.shape[1]
    row = top + int(rng.integers(6, 9))
    while row < FOOT - 6:
        x = int(rng.integers(0, 5))
        while x < wide - 2:
            last = min(x + int(rng.integers(5, 14)), wide - 1)
            pixels[row, x:last, :3] = SAWN[0]
            pixels[row + 1, x + 1:last, :3] = SAWN[4]
            x = last + int(rng.integers(2, 6))
        row += int(rng.integers(9, 13))


def pier(span, seed, top, clear_row):
    """A pier of the first screen cut sheer under the rubble of its top: banded courses, its upper end
    toothed into the wall, calm round `clear_row`."""
    pixels = np.asarray(split(span, seed, clear_row)).astype(float)
    pixels[:top] = 0
    solid = toothed(pixels[..., 3] > 0, top, seed + 3)
    under = solid & ~np.pad(solid, ((2, 0), (0, 0)))[:-2]
    kept = pixels.copy()
    coursed(kept, top, seed + 5)
    clear = np.r_[0:clear_row - 3, clear_row + 6:HEIGHT]
    pixels[clear] = kept[clear]
    pixels[under, :3] = SAWN[1]
    pixels[..., 3] = solid * 255.0

    return picture_of(pixels)


def nicked(solid, seed):
    """A split face's two ends: nearly upright, a pixel or two in or out every few rows."""
    rng = np.random.default_rng(seed)
    kept = solid.copy()
    across = np.arange(solid.shape[1])[None, :]
    for side in (0, solid.shape[1] - 1):
        lie = np.repeat(rng.choice((0, 0, 1, 1, 2, 3), HEIGHT // 5 + 1), 5)[:HEIGHT, None]
        kept &= np.abs(across - side) >= lie

    return kept


def grained(pixels, rng, *stretches):
    """The bed's own grain on a face: short level strokes, none within the rows of its own mark."""
    wide = pixels.shape[1]
    for top, foot in stretches:
        for _ in range((foot - top) // 2):
            row, left, long = int(rng.integers(top, foot)), int(rng.integers(3, wide - 6)), int(rng.integers(4, 11))
            pixels[row, left:min(left + long, wide - 3), :3] *= 0.8 if rng.random() < 0.7 else 1.14


def scarred(picture, mark, *about):
    """A face with one mark of its own on it."""
    pixels = np.asarray(picture).astype(float)
    mark(pixels, *about)

    return picture_of(pixels)


def faces():
    """The three piers of the first screen, the cart ramp's front, the camp's, the low block's and the end
    wall's, each with the run-off that crosses its joints."""
    bank = joined(scarred(pier((51, 78), 31, 141, 164), streaked_green, (15, 142, 8, 27), 3), 51, [(54, 146, 9, 40)], 11)
    gallery = joined(scarred(pier((177, 191), 33, 139, 160), cuts, ((4, 157, 9), (9, 160, 5), (11, 166, 7))), 177, [(186, 146, 6, 26)], 13)
    crate = joined(scarred(pier((257, 287), 35, 148, 168), split_slab, (13, 158, 11, 20), 3), 257, [(276, 152, 8, 30)], 15)
    ramp = freed(sawn((578, 670), 5), 6, 113, 19, 16, SAWN)
    ramp = joined(notched(ramp, 9, 114), 578, [(664, 140, 10, 44), (614, 132, 7, 40)], 3)
    camp = joined(scarred(split((754, 782), 11, 141), drained, (12, 139), 30, 9), 754, [(777, 126, 10, 50), (761, 126, 6, 14)], 5)
    low = joined(sawn((978, 1022), 14), 978, [(1015, 142, 11, 40), (990, 142, 6, 30)], 7)
    end = joined(sawn((1138, 1152), 7, spots=1), 1138, [(1147, 78, 8, 70)], 9)

    return {name: cropped(picture) for name, picture in {
        'cut-sawn-bank': bank, 'cut-sawn-gallery': gallery, 'cut-sawn-crate': crate,
        'cut-sawn-ramp': ramp, 'cut-sawn-camp': camp, 'cut-sawn-low': low, 'cut-sawn-end': end}.items()}
