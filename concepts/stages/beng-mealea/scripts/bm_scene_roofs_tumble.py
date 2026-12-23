"""What came down with the vault: stones that lie as they fell, each with the dark of its joint round it,
some tipped, one with the ribs of the roof still on it; and the den under the heap of the first bay, where
the flood of the crypt runs on."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_roofs_ground import FLOOD
from bm_scene_roofs_masonry import OTHER, STONE, WET, stone

# the ribs of a roof stone, from the lit side of each to the furrow after it
RIB = (0.4, 0.9, 0.5, 0.0, -0.5, -1.8)
# the den: [left, top, right] of its hole, and how light its far wall is
DEN, FAR = (216, 180, 262), 0.7
# the stones of the heap, the farther ones first: [left, top, right, foot, how light, its ink]
UNDER = (
    (189, 203, 212, 217, 1.8, STONE), (257, 200, 275, 217, 2.0, STONE), (190, 212, 203, 218, 2.0, OTHER),
    (208, 182, 229, 196, 2.1, STONE), (226, 166, 243, 183, 2.2, STONE), (242, 167, 261, 181, 2.8, STONE),
    (253, 180, 274, 202, 2.5, STONE),
)
# tipped ones: [middle, how long and thick, how far turned, how light, its ink, whether it has ribs]
TIPPED = (
    ((224, 200), (35, 16), -0.82, 3.5, STONE, True), ((249, 214), (14, 7), 0.22, 3.0, OTHER, False), ((205, 212), (17, 9), -0.2, 2.8, STONE, False),
)
# a lotus petal with its point down: how wide each of its rows is
PETAL = (5, 5, 5, 5, 3, 1)


def edges(there):
    """Which of its pixels have air above or to their left, and which below or to their right."""
    around = np.pad(there, 1)
    lit = there & ~(around[:-2, 1:-1] & around[1:-1, :-2])

    return lit, there & ~(around[2:, 1:-1] & around[1:-1, 2:])


def tipped(out, spot, random):
    middle, (long, thick), turn, light, ink, ribs = spot
    reach = int(np.hypot(long, thick) / 2) + 2
    y, x = np.mgrid[-reach:reach + 1, -reach:reach + 1]
    along = x * np.cos(turn) + y * np.sin(turn) + long / 2
    down = -x * np.sin(turn) + y * np.cos(turn) + thick / 2
    there = (along >= 0) & (along < long) & (down >= 0) & (down < thick)
    there &= np.minimum(along, long - along) + np.minimum(down, thick - down) > 1.8
    face = light + noise(x.shape[::-1], (7, 4), int(random.integers(1 << 20))) * 0.8 - down / thick * 0.5
    if ribs:
        whole = (down > 5) & (along > long * 0.36 + down * 0.4)
        face = np.where(whole, face + np.array(RIB)[along.astype(int) % len(RIB)], face + (down < 4) * 1.1)
        face = np.where(np.abs(down - 4.5) < 0.6, 1.0, face)

    lit, dark = edges(there)
    face = np.where(dark, face - 1.0, np.where(lit, face + 1.9, face))
    box = middle[0] - reach, middle[1] - reach, middle[0] + reach + 1, middle[1] + reach + 1
    out.seat(box, np.where(there, np.clip(face, 0.8, 7), np.nan), ink)


def den(out, foot):
    """Not a black hole: courses in the last of the light, paler to the right, where the crypt has its
    lamp, and the same water at the same height, with what it holds of the day."""
    left, top, right = DEN
    y, x = np.mgrid[top:foot, left:right]
    joint = ((y - top) % 6 == 5) | ((x + (y - top) // 6 * 7) % 13 == 0)
    wall = FAR + (x - left) / (right - left) * 1.1 - joint * 0.7 - np.clip((190 - y) / 10, 0, 1) * 0.6
    out.put((left, top, right, foot), wall, STONE)
    row, wide = y - FLOOD, right - left
    streak = noise((wide, foot - top), (8, 2), 17)
    water = 1.2 + (streak > 0.3) * 1.3 + (streak > 0.62) * 2.2 + (row == 0) * (3 + (streak > -0.1) * 1.5)
    out.put((left, top, right, foot), np.where(row >= 0, water, np.nan), WET)


def cornice(out, box, light, random):
    """The heap's highest stone is a length of the eave: a plain head he stands on, a groove, and lotus
    petals under it with their points down, the last two broken off."""
    tone = stone((box[3] - box[1], box[2] - box[0]), light, random, 1)
    wide = tone.shape[1]
    tone[6, 1:wide - 4] = 0.7
    for start in range(3, wide - 13, 7):
        tone[7:7 + len(PETAL), start - 1:start + 6] = 0.9
        for row, across in enumerate(PETAL):
            left = start + (5 - across) // 2
            tone[7 + row, left:left + across] = light + np.linspace(1.4, -0.4, across) - row * 0.12

        tone[8:10, start + 2] = light - 1

    out.seat(box, tone, STONE)

    return tone


def heap(out, foot):
    random = np.random.default_rng(61)
    den(out, foot)
    for left, top, right, down, light, ink in UNDER:
        out.seat((left, top, right, down), stone((down - top, right - left), light, random), ink)

    for spot in TIPPED:
        tipped(out, spot, random)
