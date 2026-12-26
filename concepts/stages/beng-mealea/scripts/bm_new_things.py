"""What stands on the first broken length of the causeway, out of ChatGPT's sheet of things, cut to the sizes
the game stands and jumps on."""
import numpy as np

from bm_new_grade import cooled, graded, like_screen
from bm_new_sheet import pieces, saved

PLACE = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
SHADE = np.array([0.78, 0.92, 0.9])


def without(part, rows=(), columns=()):
    return np.delete(np.delete(part, list(rows), axis=0), list(columns), axis=1)


def lookout(part):
    # shorter between its legs, and its feet end where the slabs begin
    return without(part, range(49, part.shape[0]), [18, 22, 26, 30, 34, 44, 48, 52, 56, 60])


def column(part):
    return without(part, [18, 19, 31, 32, 33, 34])


def dress(things, naga, stone):
    shaded = lambda part: graded(part, lambda values: values * SHADE)

    return {
        'moat-hood-great': graded(naga, like_screen(naga[30:76, 16:52], (28, 68), (104, 140))),
        'moat-hide-sledge': graded(things[2], stone),
        'moat-new-fern-0': shaded(things[10]),
    }


def main():
    things = [part for _, _, part in pieces('things-c')]
    # the carved stone and the deck's boards stand on the finished screen too
    stone = like_screen(things[2][3:26, 3:45], (206, 243), (129, 148))
    wood = like_screen(things[1][0:5, 2:76], (108, 177), (133, 137))
    for name, part in dress(things, pieces('naga-d')[1][2], stone).items():
        saved(part, f'{PLACE}/dress/{name}.png')

    pads = lambda values: values * SHADE
    for name, part in (('pads', things[6]), ('lotus', cooled(things[7]))):
        saved(graded(part, pads), f'{PLACE}/fx/moat-new-{name}.png')

    pillar = pieces('stones-c')[3][2]
    pillar = graded(column(pillar), like_screen(pillar[14:22, 2:18], (343, 356), (160, 167)))
    saved(graded(lookout(things[1]), wood), f'{PLACE}/decks/lookout-64.png')
    saved(graded(things[4], wood), f'{PLACE}/decks/moat-float.png')
    saved(pillar, f'{PLACE}/decks/moat-column.png')


main()
