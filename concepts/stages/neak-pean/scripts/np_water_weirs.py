"""Where any of the mission's basins runs out over lower water (render/scene/clear-water/weirs.js): the lip
it bends over, the thin fall (rework/w-falls-b) and its foam, all falling to the right, in the drain's tones, as
the Conduit alone has basins that run over (specs/25-neak-pean-conduit.js).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_weirs.py
"""
from np_art import save
from np_water_falls import STEPS, inked, stream
from np_water_join import placed, turned
from np_water_pieces import crowns, films


def lip(look):
    """The end of the painted film over a stone's edge: its water lies on row 6, its fall in the right half."""
    film = films()[3 - look % 2]

    return placed(film, (16, 12), (30 - film.width - 13, -2 if look % 2 == 0 else -1))


def foam(look):
    """Its line is row 9; what lies left of column 10 the game leaves out, as the wall stands there."""
    crown = crowns()[(0, 1, 3, 1)[look]]
    crown = turned(crown) if look > 1 else crown

    return placed(crown, (36, 12), (15 - crown.width // 2, 11 - crown.height))


def keep():
    made = {
        'weir-0': stream((8, 64), [('thin-a', 0, 0), ('single-b', 4, 24)]),
        **{f'weir-lip-{look}': lip(look) for look in range(4)},
        **{f'weir-foam-{look}': foam(look) for look in range(4)},
    }
    for name, picture in made.items():
        save(inked(picture, STEPS), f'fx/{name}.png')


if __name__ == '__main__':
    keep()
