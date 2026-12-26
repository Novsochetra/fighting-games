"""What stands loose in the Passages, out of ChatGPT's sheets `lamps-p`, `breaks-p`, `hoist-p`, `hides-r` and `hides-k`:
the raiders' lamps, the stones that come down, what one hides behind, the hoist with its winch and its box of stones."""
import numpy as np

from bm_new_roofs_things import clean, cuts, reduced
from bm_new_sheet import saved

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
# the zone's own sheets are lighter and redder than its finished screens, the older ones a little lighter
TONE, SHADE = np.array([0.88, 0.9, 0.78]), np.array([0.92, 0.88, 0.84])
# what the key has blushed on them keeps its light and takes this tone
CLAY = (1.36, 0.86, 0.6)
# but for the dish of flowers and the hoist's iron: their colours are their own
FLOWERS, IRON = ('lamps-p', 5), 'hoist-p'

# (sheet, piece, name, width, rows)
THINGS = [
    ('lamps-p', 0, 'lamp-pole', 33, 73), ('lamps-p', 1, 'lamp-block', 30, 33), ('lamps-p', 2, 'lamp-bracket', 26, 35),
    ('lamps-p', 3, 'lamp-bowl', 21, 12), ('lamps-p', 4, 'lamp-hang', 28, 55), ('lamps-p', 5, 'offering', 25, 17),
    ('lamps-p', 6, 'incense', 13, 22), ('lamps-p', 7, 'mushrooms', 34, 20), ('lamps-p', 8, 'baluster', 44, 11),
    ('breaks-p', 0, 'landed', 32, 32), ('breaks-p', 1, 'held', 39, 58), ('breaks-p', 2, 'held-roots', 38, 57),
    ('breaks-p', 3, 'stone-long', 50, 20), ('breaks-p', 4, 'stone-short', 26, 28), ('breaks-p', 5, 'prop', 30, 41),
    ('breaks-p', 6, 'prop-down', 50, 14), ('breaks-p', 7, 'prop-stone', 30, 10), ('hides-r', 3, 'hide-roof', 50, 44),
    ('hides-k', 1, 'hide-logs', 46, 38), ('hides-k', 3, 'hide-jars', 50, 38), ('hoist-p', 3, 'winch', 72, 40),
]
STAGE, BOX, ROPE = (0, 102, 100), (1, 46, 90), (2, 5)
# how long one turn of the rope may be, and the rows of it that are bound off at its ends
TURNS, BOUND = range(18, 48), 12


def toned(part, sheet, index):
    own = sheet.endswith('-p')
    part = clean(part, CLAY) if own and sheet != IRON and (sheet, index) != FLOWERS else part.copy()
    part[..., :3] = (part[..., :3] * (TONE if own else SHADE)).astype(int)

    return part


def sheets(name, known={}):
    if name not in known:
        known[name] = [toned(part, name, index) for index, part in enumerate(cuts(name))]

    return known[name]


def rope(part, width):
    """One turn of it, that goes on into itself without a seam."""
    middle = reduced(part, width, part.shape[0])[BOUND:-BOUND]
    turn = min(TURNS, key=lambda rows: np.abs(middle[rows:] - middle[:-rows]).mean())

    return middle[:turn]


def hoist():
    parts = sheets('hoist-p')
    for name, (index, width, rows) in (('hoist', STAGE), ('counterweight', BOX)):
        saved(reduced(parts[index], width, rows), f'{ART}/ride/{name}.png')

    index, width = ROPE
    saved(rope(parts[index], width), f'{ART}/ride/hoist-rope.png')


def main():
    for sheet, index, name, width, rows in THINGS:
        saved(reduced(sheets(sheet)[index], width, rows), f'{ART}/dress/pass-{name}.png')

    hoist()


if __name__ == '__main__':
    main()
