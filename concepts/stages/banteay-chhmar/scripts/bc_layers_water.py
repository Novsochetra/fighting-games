"""Paints every scenery picture of the Dry Baray, the Long Causeway and the Moat into the game:
  python bc_layers_water.py [part of a picture's name ...]
"""
import sys

import bc_layers_baray as baray
import bc_layers_far_wall as wall
import bc_layers_islets as islets
import bc_layers_silver as silver
from bc_art import save

PICTURES = {
    **{f'baray-{name}': paint for name, paint in baray.LAYERS.items()},
    'causeway-plate': silver.causeway_plate,
    'moat-plate': silver.moat_plate,
    'moat-glitter': silver.glitter,
    'lake-shore': silver.shore,
    'lake-far': wall.far,
    'lake-temple': wall.five_towers,
    'lake-wall': wall.middle,
    'lake-front-wall': wall.near,
    'lake-islets': islets.middle,
    'causeway-near': islets.near,
    'moat-near': islets.moat_near,
    'moat-lotus': islets.lotus,
    'causeway-front': silver.causeway_front,
    'moat-front': silver.moat_front,
}


def main(wanted):
    for name, paint in PICTURES.items():
        if not wanted or any(part in name for part in wanted):
            picture = paint()
            save(picture, f'{name}.png')
            print(name, picture.size, len(picture.getcolors(4096)), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
