"""The way down from the Gallery Roofs, out of ChatGPT's pictures: the broken ridge (`hole-front`), the buried hall
under it with the gilt lotus (`fall-1`, `fall-2`), and the loose stones that go down with him (`weak-r`)."""
import numpy as np
from scipy import ndimage

from bm_new_grade import graded, like_screen
from bm_new_join import grown, seam, shorter
from bm_new_roofs_things import clean
from bm_new_sheet import keyed, picture, pieces, saved

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
WIDTH, HALL, FOOT = 640, 220, 74
# the column under his feet, in the way and on the screen with the hole
MIDDLE, HOLE_MIDDLE = 290, 249
DARK = np.array([29, 17, 8])
# (picture, its columns, where they come in the way): the hall from its doors to the lotus and on to the open door
LENGTHS = [('fall-1', (85, 114), 0), ('fall-1', (0, 235), 29), ('fall-2', (2, 221), 264),
           ('fall-2', (279, 384), 483), ('fall-1', (37, 89), 588)]
# the hole in its ceiling: painted columns and rows, and the column that comes over his feet
CEILING, CEILING_MIDDLE, LAP = ((222, 306), (0, 32)), 267, 10
# the stones over the hall, without its hole, once more under its floor
UNDER = [('fall-2', (40, 380)), ('fall-1', (0, 210)), ('fall-2', (40, 130))]
# the floor is broken through from here down
FLOOR = 180
DUST_WIDTH, DUST_ROWS = 168, 62
DUST, DUSK = (1.32, 0.94, 0.68), np.array([0.86, 0.9, 0.86])


def solid(values):
    return np.concatenate([values, np.full((*values.shape[:2], 1), 255)], axis=2)


def patched(base, patch, x, y):
    """`patch` let into `base`, parted from it on both sides where the two agree best."""
    rows, columns = patch.shape[:2]
    under = base[y : y + rows, x : x + columns]
    apart = np.abs(under[..., :3] - patch[..., :3]).sum(axis=2)
    left, right = seam(apart[:, :LAP]), seam(apart[:, -LAP:])
    for row in range(rows):
        inside = slice(left[row], columns - LAP + right[row])
        under[row, inside] = patch[row, inside]


def broken():
    """Where the screen with the hole is dark, and the lit stones on both sides of it."""
    screen = picture('hole-front')
    dark = (np.abs(screen - DARK).max(axis=2) < 12) & (np.arange(384) > 200) & (np.arange(384) < 300)
    names, _ = ndimage.label(dark)
    dark = names == names[190, HOLE_MIDDLE]
    beside = ndimage.binary_dilation(dark, iterations=7) & ~dark
    lit = beside & (screen.sum(axis=2) > 150)

    return screen, dark, lit


def shaft(way, top, rows, first):
    """The dark goes on down through a floor of the way, its broken stones on both sides, from the painted
    row `first` on."""
    screen, dark, lit = broken()
    left = MIDDLE - HOLE_MIDDLE
    for row in range(rows):
        painted = min(first + row, len(screen) - 1 - (row % 24))
        for mask, colour in ((lit, screen[painted]), (dark, np.broadcast_to(DARK, (384, 3)))):
            columns = np.flatnonzero(mask[painted])
            way[top + row, columns + left, :3] = colour[columns]
            way[top + row, columns + left, 3] = 255


def hall():
    way = np.zeros((HALL, WIDTH, 4), int)
    for name, (start, end), x in LENGTHS:
        part = solid(picture(name))[:, start:end]
        way[:216, x : x + end - start] = part
        way[216:, x : x + end - start] = part[204:208]

    (start, end), rows = CEILING
    patched(way, solid(picture('fall-1'))[slice(*rows), start:end], start + MIDDLE - CEILING_MIDDLE, rows[0])

    # through the hole one sees no sky: the broken gallery is over it
    sky = way[:30, 220:360, :3]
    bright = ndimage.binary_opening(sky.sum(axis=2) > 330, iterations=2)
    bright = ndimage.binary_dilation(bright, iterations=2)
    sky[bright] = DARK
    shaft(way, 0, 12, 200)
    shaft(way, FLOOR, HALL - FLOOR, 172)

    return way


def foot():
    """The underside of the hall's floor: one course more of its great stones, and nothing of it below."""
    course = np.concatenate([solid(picture(name))[:31, slice(*columns)] for name, columns in UNDER], axis=1)
    under = np.zeros((FOOT, WIDTH, 4), int)
    under[: len(course)] = course[:, :WIDTH]
    shaft(under, 0, len(course), 170)

    return under


def hole():
    """The gallery with the ridge gone out of it, from the walk line down: painted rows 133 to 216 in 72."""
    screen = keyed('hole-front')[133:, HOLE_MIDDLE - 64 : HOLE_MIDDLE + 64]
    middle = screen[:, 51:75]
    top = int(np.flatnonzero(middle[:, 12, 3])[0])
    middle[:] = grown(middle[top:], (3, 12), top, 3)[: len(middle)] if top else middle

    return shorter(screen, (24, 66), len(screen) - 72, 3)


def stones(names, seed, size=(108, 160)):
    """The loose stones of the sheet in the air, each turning as it goes, eight pictures of them."""
    sheet = [part for _, _, part in pieces('weak-r')[7:]]
    tone = like_screen(sheet[5], (200, 300), (134, 146), 'porch-b')
    sheet = [graded(part, tone) for part in sheet]
    random = np.random.default_rng(seed)
    places = [(random.integers(0, size[0] - 28), 6 + i * (size[1] - 34) // (len(names) - 1)) for i in range(len(names))]
    for frame in range(8):
        air = np.zeros((size[1], size[0], 4), int)
        for i, (name, (x, y)) in enumerate(zip(names, places)):
            turn = (frame // 2 * (1 if i % 2 else -1)) % 4
            part = np.rot90(sheet[name], turn)
            spot = air[y : y + part.shape[0], x : x + part.shape[1]]
            spot[part[..., 3] > 0] = part[part[..., 3] > 0]

        yield air


def dust():
    """The burst of stone dust, on one foot in one frame, growing and gone."""
    # each lies in its own quarter of the sheet, its foot near the quarter's own
    sheet = clean(keyed('dust-r'), DUST)
    sheet[..., :3] = sheet[..., :3] * DUSK
    for upper, left in ((0, 0), (0, 192), (108, 0), (108, 192)):
        quarter = sheet[upper : upper + 108, left : left + 192]
        rows = np.flatnonzero((quarter[..., 3] > 0).any(axis=1))
        columns = np.flatnonzero((quarter[..., 3] > 0).any(axis=0))
        burst = quarter[rows[-1] + 1 - DUST_ROWS : rows[-1] + 1]
        middle = (columns[0] + columns[-1] + 1) // 2

        yield burst[:, middle - DUST_WIDTH // 2 : middle + DUST_WIDTH // 2]


def main():
    saved(hall(), f'{ART}/ride/fall-way.png')
    saved(foot(), f'{ART}/ride/fall-foot.png')
    saved(hole(), f'{ART}/ride/fall-hole.png')
    for index, burst in enumerate(dust()):
        saved(burst, f'{ART}/ride/fall-dust-{index}.png')

    for name, chosen, seed in (('near', (5, 0, 6, 9, 4, 1, 7), 3), ('far', (1, 8, 0, 2, 9, 3), 8)):
        for index, air in enumerate(stones(chosen, seed)):
            saved(air, f'{ART}/ride/fall-debris-{name}-{index}.png')


if __name__ == '__main__':
    main()
