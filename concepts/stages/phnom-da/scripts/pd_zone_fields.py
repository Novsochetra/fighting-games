"""Art of the Drowned Fields' own: the old sluice's tile kit and the pieces only this zone has. Every
number is seeded, so a run gives the same pictures again.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pd_zone_fields.py [kit ...]
"""
import sys

from PIL import Image

import pd_zone_fields_kit
from pd_art import save
from pd_kit_atlas import atlas
from pd_kits import hanging, in_ramps
from pd_zone_fields_apron import apron_pieces
from pd_painted_beasts import dog_pieces
from pd_zone_fields_beasts import beast_pieces
from pd_zone_fields_bounce import bounce_pieces
from pd_zone_fields_bund import bund_pieces
from pd_zone_fields_camp import camp_pieces
from pd_zone_fields_canoe import canoe_pieces
from pd_zone_fields_cast import cast_pieces
from pd_zone_fields_causeway import causeway_pieces
from pd_zone_fields_day import day_pieces
from pd_zone_fields_decks import deck_pieces
from pd_zone_fields_embers import ember_pieces
from pd_zone_fields_fire import fire_pieces
from pd_zone_fields_flame import flame_pieces
from pd_zone_fields_flood import flood_pieces
from pd_zone_fields_front import front_pieces
from pd_zone_fields_glow import glow_pieces
from pd_zone_fields_gloom import gloom_pieces
from pd_zone_fields_halos import halo_pieces
from pd_zone_fields_hang import hang_pieces
from pd_zone_fields_joins import join_pieces
from pd_zone_fields_landing import landing_pieces
from pd_zone_fields_layers import layer_pieces
from pd_zone_fields_life import life_pieces
from pd_zone_fields_palms import palm_pieces
from pd_zone_fields_piers import pier_pieces
from pd_zone_fields_props import prop_pieces
from pd_zone_fields_rick import rick_pieces
from pd_zone_fields_roots import root_pieces
from pd_zone_fields_sacks import sack_pieces
from pd_zone_fields_shade import shade_pieces
from pd_zone_fields_sluice import sluice_pieces
from pd_zone_fields_sods import sod_pieces
from pd_zone_fields_steps import step_pieces
from pd_zone_fields_stump import stump_pieces
from pd_zone_fields_toe import toe_pieces
from pd_zone_fields_under import under_pieces
from pd_zone_fields_vines import vine_pieces
from pd_zone_fields_water import water_pieces


def build_kit():
    parts = pd_zone_fields_kit.kit()
    save(in_ramps(atlas(parts), pd_zone_fields_kit), 'kit-pd-sluice.png')
    save(Image.fromarray(parts['fill']), 'fill-pd-sluice.png')
    save(hanging(parts['fringe']), 'fringe-pd-sluice.png')
    save(Image.fromarray(parts['turf']), 'top-pd-sluice.png')


def pieces_of(made, folder='dress/'):
    def build():
        for name, piece in made().items():
            save(piece, f'{folder}{name}.png')

    return build


PARTS = {
    'kit': build_kit,
    'palms': pieces_of(palm_pieces),
    'water': pieces_of(water_pieces),
    'sluice': pieces_of(sluice_pieces),
    'camp': pieces_of(camp_pieces),
    'beasts': pieces_of(beast_pieces),
    'props': pieces_of(prop_pieces),
    'joins': pieces_of(join_pieces),
    'fire': pieces_of(fire_pieces),
    'flame': pieces_of(flame_pieces),
    'layers': pieces_of(layer_pieces, ''),
    'piers': pieces_of(pier_pieces),
    'channel': pieces_of(step_pieces),
    'under': pieces_of(under_pieces),
    'sods': pieces_of(sod_pieces),
    'stump': pieces_of(stump_pieces),
    'toe': pieces_of(toe_pieces),
    'bund': pieces_of(bund_pieces),
    'apron': pieces_of(apron_pieces),
    'causeway': pieces_of(causeway_pieces),
    'landing': pieces_of(landing_pieces),
    'roots': pieces_of(root_pieces),
    'hang': pieces_of(hang_pieces),
    'rick': pieces_of(rick_pieces),
    'halos': pieces_of(halo_pieces),
    'decks': pieces_of(deck_pieces, 'decks/'),
    'embers': pieces_of(ember_pieces),
    'canoe': pieces_of(canoe_pieces),
    'sacks': pieces_of(sack_pieces),
    'vines': pieces_of(vine_pieces),
    'front': pieces_of(front_pieces),
    # these read the zone's spec or the picture of its road, so they follow each change of its ground
    'shade': pieces_of(shade_pieces),
    'gloom': pieces_of(gloom_pieces),
    'glow': pieces_of(glow_pieces),
    'bounce': pieces_of(bounce_pieces),
    'day': pieces_of(day_pieces),
    'cast': pieces_of(cast_pieces),
    'life': pieces_of(life_pieces),
    'dog': pieces_of(dog_pieces),
    'flood': pieces_of(flood_pieces, ''),
}

if __name__ == '__main__':
    for name in sys.argv[1:] or PARTS:
        PARTS[name]()
        print(name, 'done')
