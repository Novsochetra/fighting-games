"""Everything painted for the Rubble Field: its planes from the gold air to the near leaves, its set
pieces, its decks and its light, into the game's assets.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_field.py [part of a name]
"""
import sys

from bm_art import save
from bm_scene_field_air import plate
from bm_scene_field_basin import BASIN
from bm_scene_field_beards import BEARDS
from bm_scene_field_below import pit
from bm_scene_field_birds import BIRDS
from bm_scene_field_body import BODY
from bm_scene_field_breach import BREACH
from bm_scene_field_cart import CART
from bm_scene_field_climb import CLIMB
from bm_scene_field_court import COURT
from bm_scene_field_croft import CROFT
from bm_scene_field_culvert import CULVERTS, WATERWORK
from bm_scene_field_decks import DECKS
from bm_scene_field_deer import DEER
from bm_scene_field_derrick import DERRICKS
from bm_scene_field_door import lone_door
from bm_scene_field_evening import EVENING
from bm_scene_field_far import strip
from bm_scene_field_ferns import liana
from bm_scene_field_finds import FINDS
from bm_scene_field_fliers import DRAGONFLIES, FALLING
from bm_scene_field_fluff import FLUFF
from bm_scene_field_flutter import FLUTTER
from bm_scene_field_gallery import gallery
from bm_scene_field_giants import giants
from bm_scene_field_heaps import shown
from bm_scene_field_hung import HUNG
from bm_scene_field_landing import landing
from bm_scene_field_light import FX
from bm_scene_field_library import library
from bm_scene_field_lookout import LOOKOUT
from bm_scene_field_puddles import RAIN
from bm_scene_field_ramp import RAMP
from bm_scene_field_roof import hanging_near, last_bough, near, roof
from bm_scene_field_shade import SHADES, mist
from bm_scene_field_slits import STRIPES
from bm_scene_field_span import BRACKET, SPAN
from bm_scene_field_spring import SPRING
from bm_scene_field_sunk import SUNKEN
from bm_scene_field_thicket import thicket
from bm_scene_field_timber import DRESS
from bm_scene_field_tones import NEAR_LEAF
from bm_scene_field_tree import great_tree, toes_before
from bm_scene_field_trestle import TRESTLE
from bm_scene_field_undercourt import UNDERCOURT

ROOT, LAKE = 'backdrops/beng-mealea', 'sprites/lake'
PLANES = {
    'field-air': plate, 'field-far': strip, 'field-giants': giants, 'field-thicket': thicket, 'field-roof': roof,
    'field-bough': last_bough, 'field-near': near, 'field-hang': hanging_near, 'field-mist': mist,
}

PIECES = {
    'field-lone-door': lone_door, 'field-great-tree': great_tree, 'field-gallery': gallery, 'field-landing': landing, 'field-library': library,
    'field-pit': pit, 'field-toes': toes_before, **CART, **CROFT, **HUNG, **BRACKET,
    **{f'field-liana-{long}': lambda long=long: shown(liana(long, long), NEAR_LEAF) for long in (58, 74, 92)},
    **DRESS, **BEARDS, **BIRDS, **DEER, **CLIMB, **SPRING, **COURT, **RAMP, **TRESTLE, **LOOKOUT, **BREACH, **BASIN, **UNDERCOURT, **BODY, **CULVERTS, **RAIN,
    **DERRICKS, **DRAGONFLIES,
}
MOST = 48
# with their contact shadows, half clear
SOFT = ('field-mist', 'field-gable', 'field-rice', 'field-bundle', 'field-cart')
# what breaks and what drops keeps to the frames of the game's own sheets
SHEETS = {**FINDS, **SPAN}


def main(part=''):
    made = [(PLANES, ''), (PIECES, 'dress/'), (DECKS, 'decks/'), ({**FX, **SHADES, **STRIPES, **WATERWORK, **SUNKEN, **FLUFF, **FALLING, **FLUTTER, **EVENING}, 'fx/')]
    for pictures, folder in made:
        for name, paint in pictures.items():
            if part in name:
                print(save(paint(), f'{ROOT}/{folder}{name}.png', MOST, soft=folder == 'fx/' or name in SOFT).name)

    for name, paint in SHEETS.items():
        if part in name:
            print(save(paint(), f'{LAKE}/{name}.png', soft=True).name)


if __name__ == '__main__':
    main(*sys.argv[1:2])
