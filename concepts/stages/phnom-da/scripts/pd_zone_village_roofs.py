"""Clay tile roofs for the village's best house: courses of tiles seen from the eave's side, a ridge
of round tiles, the gable's board up each end with its horn of a finial, wet glints on the storm's
side and moss where the rain sits longest."""
import numpy as np

from pd_zone_village_matter import INK, blank, box, letters, lay

TILES = [(24, 21, 27), (40, 31, 35), (60, 43, 43), (82, 57, 51), (104, 73, 61), (126, 90, 72),
         (150, 112, 88), (176, 140, 110)]
WET = (150, 160, 162)
MOSS = [(40, 58, 40), (66, 88, 50), (100, 122, 64)]
BOARD = [(30, 26, 28), (66, 54, 46), (108, 90, 70), (150, 128, 98)]


def cuts(rng, width, narrow, wide):
    """Where each tile of a course starts: tiles of a few widths, never two joints a column apart."""
    out, x = [], -int(rng.integers(0, wide))
    while x < width:
        out.append(x)
        x += int(rng.integers(narrow, wide + 1))

    return out


# tiles that have slipped a row, by their course and their place in it, and those that are gone
SLIPPED = {(1, 9), (2, 16), (3, 11), (5, 15), (6, 9), (7, 13), (8, 7)}
LOST = {(4, 13), (7, 8)}


def tile_levels(rng, width, height, course, sag, worn=False):
    """A level for every spot: each tile lit at its top, its lip's shade on the course under it. `worn`:
    with the tiles that have slipped or gone."""
    level = np.full((height, width), -9.0)
    dips = np.round(sag * np.sin(np.pi * np.arange(width) / max(1, width - 1))).astype(int)
    rows = height // course + 2
    joints = [cuts(rng, width, 4, 6) for _ in range(rows)]
    own = [rng.normal(0, 0.6, len(row)) for row in joints]
    for x in range(width):
        for y in range(height):
            down = y - dips[x]
            if down < 0:
                continue
            row, within = divmod(down, course)
            tile = np.searchsorted(joints[row], x, 'right') - 1
            start = joints[row][tile]
            if worn and (row, tile) in LOST:
                level[y, x] = 1.2 if within % 2 else 0
                continue
            within -= worn and (row, tile) in SLIPPED
            lit = 4.6 - within * 0.55 + own[row][tile] - 1.1 * x / width
            lit -= 2.4 if within == course - 1 else 0
            # a tile's lip curls up into the joint at each of its ends
            lit -= 2.2 if x == start else 1.4 if within == course - 2 and x == start + 1 else 0
            level[y, x] = lit if within >= 0 else 0

    return level, joints, dips


def glints(canvas, rng, joints, dips, course, top):
    """Wet light on a tile's lower lip here and there, most of it on the storm's (left) side."""
    width = canvas.shape[1]
    for row, starts in enumerate(joints):
        for start in starts:
            if rng.random() > 0.16 - 0.3 * max(0, start) / width:
                continue
            for x in range(max(0, start + 1), min(width, start + 2 + int(rng.integers(0, 2)))):
                y = top + row * course + course - 2 + dips[x]
                if 0 <= y < canvas.shape[0] and canvas[y, x, 3]:
                    canvas[y, x] = (*WET, 255)


def mossy(canvas, rng, spots):
    """Cushions of moss on the lower courses, lit along their tops."""
    for x, y, wide in spots:
        for i in range(wide):
            tall = 1 + round(1.6 * np.sin(np.pi * (i + 0.5) / wide) + rng.uniform(-0.4, 0.4))
            for down in range(max(1, tall)):
                if canvas[y + down, x + i, 3]:
                    canvas[y + down, x + i] = (*MOSS[2 if down == 0 and i % 3 else 1 if down == 0 else 0], 255)


def tiled(rng, width, height, course=4, sag=1, worn=False):
    level, joints, dips = tile_levels(rng, width, height, course, sag, worn)
    out = blank(width, height)
    steps = np.clip(np.round(level), 0, len(TILES) - 1).astype(int)
    out[level > -8] = np.dstack([np.array(TILES, np.uint8)[steps], np.full(level.shape, 255, np.uint8)])[level > -8]
    glints(out, rng, joints, dips, course, 0)

    return out


def ridge_cap(canvas, left, right, row, sag=1):
    """The ridge's round tiles, a joint every seven, sagging with the roof."""
    for x in range(left, right):
        dip = round(sag * np.sin(np.pi * (x - left) / max(1, right - left - 1)))
        joint = (x - left) % 7 == 0
        for down, colour in enumerate((INK, TILES[6], TILES[4], TILES[2], INK)):
            shade = TILES[1] if joint and 0 < down < 4 else colour
            canvas[row + dip + down, x] = (*shade, 255)


HORN = ['kk..', 'kbk.', '.kbk', '.kbk', '.kbk']
HORN_INKS = {'k': INK, 'b': BOARD[3]}


def shaped(canvas, left_at, right_at):
    """Cuts a roof to its two ends, given as a column for each row."""
    for y in range(canvas.shape[0]):
        canvas[y, :max(0, left_at(y))] = 0
        canvas[y, right_at(y) + 1:] = 0

    return canvas


def hip_cap(canvas, edge_at, top, bottom, side):
    """Round tiles down a hip, from the ridge's end to the eave, lit on the storm's side."""
    for y in range(top, bottom):
        edge = edge_at(y)
        for i, colour in enumerate((INK, TILES[6] if side < 0 else TILES[4], TILES[3], TILES[1])):
            canvas[y, edge - side * i] = (*colour, 255)


def upper_roof(rng, width=120, height=50, ridge=8, sag=2):
    """The house's steep roof, hipped at both ends up to a short ridge whose ends carry the horns of
    its finials, its middle sagging a little with age."""
    canvas = blank(width, height)
    lay(canvas, tiled(rng, width, height - ridge - 3, 4, sag, worn=True), 0, ridge + 3)
    slant = 0.4
    left_at = lambda y: 13 + round(max(0, height - 1 - y) * slant)
    right_at = lambda y: width - 15 - round(max(0, height - 1 - y) * slant)
    shaped(canvas, left_at, right_at)
    hip_cap(canvas, left_at, ridge + 2, height, -1)
    hip_cap(canvas, right_at, ridge + 2, height, 1)
    ridge_cap(canvas, left_at(ridge + 2) - 1, right_at(ridge + 2) + 2, ridge, sag)
    mossy(canvas, rng, [(70, 38, 6), (84, 42, 5), (40, 44, 4), (60, 26, 3)])
    horn = letters(HORN, HORN_INKS)
    lay(canvas, horn, left_at(ridge + 2) - 3, ridge - 4)
    lay(canvas, horn[:, ::-1], right_at(ridge + 2), ridge - 4)

    return canvas


def skirt(rng, width=120, height=13):
    """The lower roof over the walls, wider than the upper, its ends cut back toward the top."""
    canvas = tiled(rng, width, height, 4, 1)
    shaped(canvas, lambda y: round((height - 1 - y) * 0.7), lambda y: width - 2 - round((height - 1 - y) * 0.7))
    box(canvas, 0, height - 1, width, height, INK)

    return canvas
