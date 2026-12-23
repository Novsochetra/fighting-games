"""Every picture of the Naga Causeway's own scene: its sky, far shore, water and near planes, the gate
house, the naga rail, and what lies on the water before the road.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_causeway.py [name ...]
"""
import sys

from PIL import Image

from bm_art import save
from bm_props_matter import grounded
from bm_save import BACKDROPS, home_of
from bm_scene_causeway_bay import bay_lamp, crown_deck
from bm_scene_causeway_beast import FRAMES as BREATHED, buffalo
from bm_scene_causeway_beds import BEDS, bed
from bm_scene_causeway_blocks import fallen
from bm_scene_causeway_boat import dugout
from bm_scene_causeway_breach import broken_column, float_of_canes
from bm_scene_causeway_covers import bamboo, lintel
from bm_scene_causeway_dapple import FRAMES as DAPPLED, dapple
from bm_scene_causeway_far import giants_flow, shore
from bm_scene_causeway_fence import fence
from bm_scene_causeway_fig import ferry_fig
from bm_scene_causeway_fire import CANDLE, FIRE, GLINTS, THROWN, candlelight, firelight, gong_light, warm_water
from bm_scene_causeway_front import FRAMES as BENT, KINDS, front
from bm_scene_causeway_garland import FRAMES as SWUNG, crownless, faded_garland, garland, roof_green, short_garland
from bm_scene_causeway_gate import drum, gate_house, pillars, rail_pieces, sized, slope
from bm_scene_causeway_gong import FRAMES as STRUCK, stand
from bm_scene_causeway_grove import grove, tree_flow
from bm_scene_causeway_hall import MOTES, hall_light, hall_motes
from bm_scene_causeway_hearth import FRAMES as BURNT, hearth
from bm_scene_causeway_hoods import HOODS, hood_of
from bm_scene_causeway_isles import isles
from bm_scene_causeway_mirror import glitter, mirrored, sun_road
from bm_scene_causeway_mist import LOW, mist
from bm_scene_causeway_mooring import mooring
from bm_scene_causeway_near import FRAMES, near_water
from bm_scene_causeway_offerings import by_the_spirit_house, in_the_gate, lotus_bowl
from bm_scene_causeway_rail import short_rail
from bm_scene_causeway_ripples import FRAMES as RIPPLES, ripple
from bm_scene_causeway_road import road_piece
from bm_scene_causeway_sky import clouds, sky
from bm_scene_causeway_sledge import sledge
from bm_scene_causeway_small import small
from bm_scene_causeway_smoke import FRAMES as RISEN, smoke
from bm_scene_causeway_sway import FRAMES as SWAYED, STRETCHES, sway
from bm_scene_causeway_under import under

ROOT = 'backdrops/beng-mealea'
# where the lotus post is in the rail's painting
POST = 4


WET = (('ring', 6), ('splash-large', 9))


def shared(name):
    return Image.open(home_of(BACKDROPS / f'{name}.png')).convert('RGBA')


def standing(picture):
    return grounded(picture, 'moat')


def played(name, make, count):
    """A picture for each frame, by its number."""
    return {f'{name}-{i}': lambda i=i: make(i) for i in range(count)}


PICTURES = {
    'moat-sky': sky,
    'moat-clouds': clouds,
    'moat-shore': lambda: shore(alone=False),
    'moat-shore-flow': giants_flow,
    'moat-mirror': lambda: mirrored(shore()),
    'moat-mirror-flow': glitter,
    'moat-mist': mist,
    'moat-mist-low': lambda: mist(LOW, 23),
    'moat-isles': isles,
    'moat-grove': grove,
    'moat-grove-flow': tree_flow,
    'moat-under': under,
    'moat-fig': ferry_fig,
    'dress/moat-road': road_piece,
    # what others are cut from or mirror comes before them
    'decks/moat-gate': lambda: crownless(gate_house()),
    'decks/moat-column': broken_column,
    'decks/moat-mooring': mooring,
    'decks/moat-float': float_of_canes,
    'decks/moat-crown': crown_deck,
    **played('dress/moat-lamp-bay', bay_lamp, 4),
    'dress/moat-hide-sledge': sledge,
    'dress/moat-hide-bamboo': bamboo,
    'dress/moat-hide-lintel': lintel,
    'dress/moat-lotus-bowl': lotus_bowl,
    **played('dress/moat-gong-stand', stand, STRUCK),
    **played('dress/moat-candles-low', by_the_spirit_house, 4),
    **played('dress/moat-offering', in_the_gate, 4),
    **played('dress/moat-garland-sway', garland, SWUNG),
    **played('dress/moat-garland-faded', faded_garland, SWUNG),
    **played('dress/moat-garland-short', short_garland, SWUNG),
    **played('dress/moat-hearth', hearth, BURNT),
    **played('dress/moat-kingfisher', lambda i: small('kingfisher', i), 3),
    **played('dress/moat-snail', lambda i: small('snail', i), 2),
    **played('fx/moat-near', near_water, FRAMES),
    **{key: make for name in BEDS for key, make in played(f'fx/moat-bed-{name}', lambda i, name=name: bed(name, i), 4).items()},
    **{key: make for name in KINDS for key, make in played(f'fx/moat-front-{name}', lambda i, name=name: front(name, i), BENT).items()},
    **{key: make for name in STRETCHES for key, make in played(f'fx/moat-sway-{name}', lambda i, name=name: sway(name, i), SWAYED).items()},
    **played('fx/moat-roof-green', roof_green, SWUNG),
    **played('fx/moat-dugout', dugout, 4),
    **played('fx/moat-buffalo', buffalo, BREATHED),
    **played('fx/moat-ripple', ripple, RIPPLES),
    **played('fx/moat-dapple', dapple, DAPPLED),
    **played('fx/moat-smoke', smoke, RISEN),
    **played('fx/moat-sun-road', sun_road, 4),
    **played('fx/moat-gong-light', gong_light, len(THROWN)),
    # the moat's own rings and splashes, by the name of the clear water in the vaults
    **{f'fx/{name}-shoal-{i}': lambda name=name, i=i: shared(f'fx/{name}-{i}') for name, count in WET for i in range(count)},
    'fx/moat-hall-light': lambda: hall_light(pillars()),
    **played('fx/moat-hall-motes', lambda i: hall_motes(i, pillars()), MOTES),
    **played('fx/moat-firelight', firelight, FIRE),
    **played('fx/moat-candlelight', candlelight, CANDLE),
    **played('fx/moat-warm-water', warm_water, GLINTS),
    'decks/moat-eave-left': lambda: slope('left'),
    'decks/moat-eave-right': lambda: slope('right'),
    'decks/moat-drum': drum,
    'decks/moat-fallen': fallen,
    **{f'dress/moat-hood-{name}': lambda hood=hood: hood_of(hood) for name, hood in HOODS.items()},
    'dress/moat-rail-right': short_rail,
    'dress/moat-lotus-post': lambda: standing(sized(rail_pieces()[POST])),
}

SOFT = ('dress/', 'mist', 'smoke', 'motes', 'shoal')
PATHS = {f'{ROOT}/{name}': make for name, make in PICTURES.items()} | {'sprites/lake/bm-fence-moat': fence}

if __name__ == '__main__':
    wanted = sys.argv[1:]
    for name, make in PATHS.items():
        if not wanted or any(one in name for one in wanted):
            picture = make()
            save(picture, f'{name}.png', 72, soft=any(part in name for part in SOFT))
            print(name, picture.size)
