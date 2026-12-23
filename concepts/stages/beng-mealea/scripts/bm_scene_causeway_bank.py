"""The moat's bank where the causeway starts: laterite in uneven lumps out of red earth, undercut by the water,
turf over its brow and roots down to the moat; and its end, gone down in steps before the stair, with two
blocks of it half in the water."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_causeway_block import lay
from bm_scene_causeway_green import root, tuft

BROW = 184
# (x, row, how long, how thick) and (x, how tall), from the picture's left
ROOTS = ((28, 195, 12, 1), (64, 197, 16, 2), (73, 196, 9, 1), (118, 198, 12, 1), (146, 196, 15, 2), (155, 199, 11, 1), (198, 195, 14, 1),
         (227, 194, 18, 2), (235, 198, 10, 1), (267, 197, 13, 1))
TUFTS = ((19, 6), (52, 4), (91, 7), (136, 5), (171, 7), (190, 4), (221, 6), (252, 5), (274, 8), (287, 5))


def lump(sheet, middle, size, tone, seed, ink='laterite'):
    """One round-cornered lump, lit from the upper left, dark where it turns under."""
    (x, y), (wide, tall) = middle, size
    rows, columns = np.mgrid[-tall - 1:tall + 2, -wide - 1:wide + 2]
    ragged = noise((columns.shape[1], max(8, columns.shape[0])), (5, 4), seed)[:columns.shape[0]] * 0.14
    far = (np.abs(columns / (wide + 0.5)) ** 2.7 + np.abs(rows / (tall + 0.5)) ** 2.7) ** (1 / 2.7) + ragged
    lit = -columns / wide * 0.5 - rows / tall * 0.95
    pits = noise((columns.shape[1], max(8, columns.shape[0])), (3, 2), seed + 1)[:columns.shape[0]]
    face = tone + np.select([lit > 0.85, lit > 0.45, lit < -0.75, lit < -0.3], [1.9, 0.9, -1.8, -0.9], 0)
    face += np.where(pits > 0.6, 0.8, np.where(pits < -0.6, -1, 0))
    face = np.where(far > 0.84, np.where(lit > 0.35, face, 0.6), face)
    lay(sheet, np.where(far < 1, face, np.nan), (x - wide - 1, y - tall - 1), ink)


def under_line(x, seed=4):
    """The lowest row of the bank over the water: it hangs, never level."""
    wave = noise((512, 8), (19, 8), seed)[0] * 4 + noise((512, 8), (7, 8), seed + 1)[0] * 2

    return 205 + wave[np.asarray(x) % 512]


def earth(sheet, left, right):
    """The red earth between the lumps, darker as it goes under."""
    x = np.arange(left, right)
    foot = under_line(x)
    rows = np.arange(BROW, 212)[:, None]
    grain = sheet.patch[rows % 200, x] * 0.8 + sheet.grit[rows % 200, x] * 0.5
    tones = 3.2 - (rows - BROW) / 8 + grain
    tones = np.where(rows < foot[None], np.clip(tones, 0.4, 4), np.nan)
    lay(sheet, tones, (left, BROW), 'earth')


def lumps(sheet, left, right):
    """Three loose courses of laterite as big as those that slid off its end, never two alike, gaps of earth
    between them."""
    random = np.random.default_rng(17)
    for row, sizes, tone in ((200, (7, 11), 3.0), (195, (6, 11), 3.6), (189, (8, 13), 4.2)):
        x = left + int(random.integers(0, 9))
        while x < right - 4:
            wide, tall = int(random.integers(*sizes)), int(random.integers(4, 7))
            y = max(BROW + tall, row + int(random.integers(-2, 3)))
            if y + tall < under_line(x) + 4 and random.random() < 0.94:
                lump(sheet, (x + wide, y), (wide, tall), tone + random.uniform(-0.4, 0.4), int(random.integers(999)))

            x += wide * 2 + int(random.choice((-1, 0, 1, 3, 7)))


def turf(sheet, left, right):
    """Grass over the brow: a lit row, and a hem of blades that hangs in heavy and light places."""
    x = np.arange(left, right)
    heavy = noise((512, 8), (23, 8), 9)[0][x % 512] * 3.4 + noise((512, 8), (5, 8), 10)[0][x % 512] * 2
    for i, at in enumerate(x):
        long = max(2, round(4 + heavy[i] + (at % 3 == 0) * 1.6))
        tones = np.linspace(4.6, 1.3, long) + (0.7 if at % 5 == 0 else 0)
        tones[0] = 5 if sheet.grit[3, at] > -0.4 else 4
        lay(sheet, tones[:, None], (at, BROW), 'leaf')


def bank(sheet, left, right):
    earth(sheet, left, right)
    lumps(sheet, left, right)
    turf(sheet, left, right)
    for x, row, long, thick in ROOTS:
        root(sheet, x, row, long, x, thick)

    for x, tall in TUFTS:
        tuft(sheet, x, BROW, 6, tall, 5)


# (middle, how wide and tall it is to each side), all from the picture's left: the bank's end, lump under lump
END = ((295, 189, 9, 5), (307, 191, 8, 5), (302, 199, 10, 6), (316, 200, 7, 5))
# the two that slid on into the moat; the water breaks round them (LOOSE in bm_scene_causeway_held.py)
LOOSE = ((333, 203, 9, 6), (353, 207, 6, 4))


def slump(sheet):
    for i, (x, y, wide, tall) in enumerate(END + LOOSE):
        lump(sheet, (x, y), (wide, tall), 3.7 if i % 3 else 3.1, 40 + i)

    for x, row, tall in ((297, 184, 5), (310, 187, 4)):
        tuft(sheet, x, row, 5, tall, 4)
