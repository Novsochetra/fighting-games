"""What the quarrymen left on the cut's back walls: a block half freed from its bench and the bed a block was
lifted out of; and what grew since, moss that hangs off a lip in clumps. Columns and rows are the wall
picture's own."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_quarry import WALL
from pd_zone_cut_stone import MOSS


def freed(picture, left, top, wide, tall, ramp=WALL):
    """A block half freed from its bench: a kerf down either side of it from the bench's top, the crack
    of its last split along its foot, its face a tone lighter than the rock. No dots between the kerfs:
    two of them look back at whoever comes."""
    pixels = rgba(picture)
    face = pixels[top:top + tall, left:left + wide, :3]
    lighter = {tuple(ramp[i]): ramp[i + 1] for i in range(len(ramp) - 1)}
    for row in range(tall):
        for x in range(wide):
            face[row, x] = lighter.get(tuple(face[row, x]), face[row, x])
    for x in (left, left + wide):
        pixels[top:top + tall + 2, x:x + 2, :3] = ramp[0]
        pixels[top:top + tall + 1, x + 2, :3] = ramp[4]

    rng = np.random.default_rng(wide + top)
    row = top + tall
    for x in range(left + 2, left + wide):
        row = int(np.clip(row + rng.choice((-1, 0, 0, 0, 1)), top + tall - 1, top + tall + 2))
        if rng.random() < 0.88:
            pixels[row, x, :3] = ramp[0]
            pixels[row + 1, x, :3] = ramp[4]

    return picture_of(pixels)


def bed(picture, left, top, wide, tall):
    """Where a block was lifted out: a shallow square recess, its back two courses of the same stone in the
    shade of its lintel, its right side open to the light, rain standing on its floor."""
    pixels = rgba(picture)
    hole = pixels[top:top + tall, left:left + wide, :3]
    hole[:] = WALL[2]
    hole[tall // 2, 3:-5] = WALL[1]
    hole[tall // 2 + 1, 4:-6] = WALL[3]
    hole[2:tall // 2, wide * 3 // 5] = WALL[1]
    hole[:3] = WALL[1]
    hole[0] = WALL[0]
    hole[:, :2] = WALL[1]
    hole[:, -2:] = WALL[3]
    hole[-2] = WALL[4]
    hole[-1] = WALL[5]

    return picture_of(pixels)


def weathered(picture, seed, ramp, apart=20):
    """Laterite's own worm holes, in level beds, one to `apart` pixels, and the rain that runs down the
    face in threads."""
    pixels = rgba(picture)
    rows, columns = pixels.shape[:2]
    rng = np.random.default_rng(seed)
    beds = wavy((rows, columns), 30, 7, seed)
    for _ in range(rows * columns // apart):
        row, x = int(rng.integers(3, rows - 3)), int(rng.integers(3, columns - 5))
        if beds[row, x] > -0.1 and pixels[row, x - 1:x + 4, 3].all() and pixels[row + 1, x, 3]:
            wide = int(rng.integers(2, 4))
            pixels[row, x:x + wide, :3] = ramp[1]
            pixels[row + 1, x:x + wide, :3] = ramp[4]
            if rng.random() < 0.3:
                pixels[row + 1, x, :3] = ramp[5]
    for _ in range(columns // 11):
        x, row = int(rng.integers(3, columns - 3)), int(rng.integers(4, rows // 2))
        for down in range(int(rng.integers(8, 30))):
            if row + down < rows and pixels[row + down, x, 3]:
                pixels[row + down, x, :3] = ramp[3 if down else 4]

    return picture_of(pixels)


def clumped(picture, steps, seed, most=9):
    """Moss under each bench's lip in whole clumps, longest in their middles, bare stone between; every
    strand of it a length of its own, or a clump is a flat green pennant."""
    pixels = rgba(picture)
    rng = np.random.default_rng(seed)
    length = wavy((8, pixels.shape[1]), 13, 8, seed)[0] * most + wavy((8, pixels.shape[1]), 4, 8, seed + 1)[0] * 2
    strands = rng.choice((-3, -1, 0, 0, 1, 3), pixels.shape[1])
    for left, right, top in steps:
        for x in range(max(left, 0), min(right, pixels.shape[1])):
            long = int(length[x] + strands[x]) if length[x] >= 1 else 0
            for down in range(max(long, 0)):
                if top + down < pixels.shape[0] and pixels[top + down, x, 3]:
                    tone = 3 if down == 0 else 2 if down < long * 0.4 else 1 if down < long - 1 else 0
                    tone += int(strands[x] > 0 and 0 < down < long * 0.7) - int(rng.random() < 0.18)
                    pixels[top + down, x, :3] = MOSS[min(max(tone, 0), 3)]

    return picture_of(pixels)


def rinsed(picture, box, seed, ramp=WALL, courses=0):
    """A stretch `(left, right, top, foot)` the run-off keeps clean, so a dark fighter stands clear of it: a
    tone or two up the ramp, ragged at its ends, lime left in two broken threads and a cushion of moss. `courses`: a broken joint every so many rows."""
    left, right, top, foot = box
    pixels = rgba(picture)
    rng = np.random.default_rng(seed)
    lie = wavy((foot - top, right - left), 7, 11, seed)
    order = {tuple(tone): i for i, tone in enumerate(ramp)}
    for row, column in np.ndindex(foot - top, right - left):
        away = min(column, right - left - 1 - column) / 6 + lie[row, column]
        tone = order.get(tuple(pixels[top + row, left + column, :3]))
        if tone is not None and away > 0.2:
            joint = courses and (row + column // 23 * 3) % courses == 4 and lie[row, column] > -0.35
            pixels[top + row, left + column, :3] = ramp[min(max(tone + 1, 2), 4) - bool(joint)]
    for share, first, long in ((0.36, 2, 26), (0.68, 6, 19)):
        x = left + round((right - left) * share)
        for down in range(long):
            if rng.random() < 0.8:
                pixels[top + first + down, x + (down > long * 0.6), :3] = ramp[5 if down < long * 0.6 else 4]

    return picture_of(pixels)
