"""Makes the Laterite Cut's own dressing, into `assets/backdrops/phnom-da/dress/`: its back walls,
the shear legs, the smith's forge, the falls, the quarry's pieces and sawn faces, the shade under its
roofs, the yard's rock before the flood and the rims the lightning lays.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 concepts/stages/phnom-da/scripts/pd_zone_cut.py [part ...]

One seed a piece, so a rerun gives the same pictures.
"""
import sys

import numpy as np
from PIL import Image

from pd_art import BACKDROPS, save
from pd_hill_kit import fewer_colours, indexed
from pd_fx_tools import glow, wavy
from pd_zone_cut_adrift import adrift
from pd_zone_cut_afloat import afloat
from pd_zone_cut_blown import blown_things
from pd_painted_swimmers import cut_swimmers
from pd_zone_cut_crane import crane
from pd_zone_cut_falls import falls
from pd_zone_cut_face import camp_face, yard_face
from pd_zone_cut_faces import faces
from pd_zone_cut_flames import flames
from pd_zone_cut_fore import fore_layers
from pd_zone_cut_growth import growth
from pd_zone_cut_hearth import hearths
from pd_zone_cut_hole import hole_parts
from pd_zone_cut_horse import horses
from pd_zone_cut_lit import lit_tops
from pd_zone_cut_mirror import mirrors
from pd_zone_cut_near import near_layers
from pd_zone_cut_props import props
from pd_zone_cut_rims import rims
from pd_zone_cut_rims_walls import wall_rims
from pd_zone_cut_scaffold import scaffold_pieces
from pd_zone_cut_seep import seep
from pd_zone_cut_shade import shades
from pd_zone_cut_shrine import shrines
from pd_zone_cut_sky import clouds, lights
from pd_zone_cut_smithy import smithy
from pd_zone_cut_springs import springs
from pd_zone_cut_strike import strikes
from pd_zone_cut_walls import walls
from pd_zone_cut_wind import kingfisher_flick, windblown

SCENERY = 112


def flash():
    """`fx/cut-flash`: a storm's light inside a cloud, laid onto the sky for a third of a second."""
    rows, columns = np.mgrid[0:96, 0:220]
    away = np.hypot((columns - 110) / 110, (rows - 48) / 48)
    billow = wavy((96, 220), 26, 15, 41) * 0.22 + wavy((96, 220), 9, 6, 42) * 0.1

    return {'cut-flash': glow(np.clip(1 - away + billow * (1 - away), 0, 1) ** 1.4, (196, 214, 218), 1.0, 7)}


# the beam that carries the spur, in the yard wall's own picture: `(left, top, right, foot)`
BEAM = (38, 93, 146, 108)


def spur_beam():
    """`cut-spur-beam`: the beam again and the wall right under it, laid over the teeth of the rock it carries,
    so they end on it and never hang through it."""
    return {'cut-spur-beam': Image.open(BACKDROPS / 'dress/cut-wall-yard.png').convert('RGBA').crop(BEAM)}


def rock_faces():
    return {'cut-yard-face': yard_face(), 'cut-camp-face': camp_face()}


# the walls first: the lightning's rims are drawn from them
PARTS = {'walls': (walls, SCENERY), 'beam': (spur_beam, None), 'seep': (seep, None), 'crane': (crane, 56), 'smithy': (smithy, None), 'strikes': (strikes, None), 'falls': (falls, None), 'springs': (springs, None),
         'flash': (flash, None), 'props': (props, None), 'sawn': (faces, None), 'shades': (shades, None),
         'lit': (lit_tops, None), 'face': (rock_faces, None), 'hole': (hole_parts, None), 'rims': (rims, None), 'wall-rims': (wall_rims, None), 'scaffold': (scaffold_pieces, None),
         'wind': (windblown, None), 'blown': (blown_things, None), 'swimmers': (cut_swimmers, None), 'growth': (growth, None), 'near': (near_layers, 0), 'fore': (fore_layers, 0),
         'kingfisher': (kingfisher_flick, None), 'adrift': (adrift, None), 'afloat': (afloat, None), 'mirror': (mirrors, None), 'horse': (horses, None), 'clouds': (clouds, None), 'flames': (flames, None),
         'hearth': (hearths, None), 'shrines': (shrines, None), 'lights': (lights, None)}
# where each part's pictures go: its folder in the mission's backdrops
FOLDERS = {'flash': 'fx/', 'lights': 'fx/', 'near': '', 'fore': '', 'clouds': '', 'horse': 'decks/'}


def stored(picture, colours):
    """In a palette of so many colours; 0 keeps every colour it has, None stores it as it is."""
    if colours is None:
        return picture

    return indexed(fewer_colours(picture, colours) if colours else picture)


def main(names):
    for name in names or PARTS:
        make, colours = PARTS[name]
        for piece, picture in make().items():
            save(stored(picture, colours), f"{FOLDERS.get(name, 'dress/')}{piece}.png")
            print(piece, picture.size)


if __name__ == '__main__':
    main(sys.argv[1:])
