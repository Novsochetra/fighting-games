"""Makes the hill's first backdrops, `assets/backdrops/phnom-da/`: the Laterite Cut's far country, tower
and spill, the sky over the terraces, and the layers the zones' own scripts start from (`pieces/`).

    ~/flux3-env/bin/python concepts/stages/phnom-da/scripts/pd_back_hill.py [name ...]

Each layer is composed from pieces of the paintings, never a painting made small; one seed, so a
rerun gives the same picture. `pd_hill_look.py` shows them as the game lays them.
"""
import sys

from pd_art import save
import pd_hill_court as court
import pd_hill_cut as cut
from pd_hill_kit import indexed
from pd_zone_terraces_far import sky

LAYERS = {
    'cut-far': cut.cut_far,
    'tower-mid': cut.tower_mid,
    'cut-spill': cut.cut_spill,
    'cut-front': cut.cut_front,
    'sky-break': sky,
    'sky-gold': court.sky_gold,
    'summit-far': court.summit_far,
}


def main(names):
    for name in names or LAYERS:
        picture = LAYERS[name]()
        save(indexed(picture), f'{name}.png')
        print(name, picture.size)


if __name__ == '__main__':
    main(sys.argv[1:])
