"""Every picture of the Gallery Roofs and of the fall at their end.

    python3 bm_scene_roofs.py              # all of them
    python3 bm_scene_roofs.py roofs-heap fig   # some
"""
import sys

from PIL import Image

from bm_art import BACKDROPS, save
from bm_scene_fall import cuts
from bm_scene_fall_air import FAR, NEAR, collapse, debris, her, motes
from bm_scene_fall_water import pour, spill
from bm_scene_roofs_bough import bough
from bm_scene_roofs_camp import finials, krama, lean_to, over_the_watch, tower, watch
from bm_scene_roofs_cloth import tarp
from bm_scene_roofs_fig import boughs, fig
from bm_scene_roofs_fire import cooking
from bm_scene_roofs_front import gable, leaning_giant, tossing, tuft
from bm_scene_roofs_ends import climb, heel, roof_end, torn_end
from bm_scene_roofs_floor import camp_floor, gallery_floor
from bm_scene_roofs_gallery import back_wall
from bm_scene_roofs_growth import creeper, drift, shaded_stones, taro
from bm_scene_roofs_hall import hall, rubble
from bm_scene_roofs_held import fallen_trunk, held_stone
from bm_scene_roofs_lamplight import lit_eave
from bm_scene_roofs_last import bay
from bm_scene_roofs_light import ridge_light
from bm_scene_roofs_net import over_ledge, squeezed
from bm_scene_roofs_piers import first_wall, joint_wall, second_wall
from bm_scene_roofs_porch import bars, spill as sill_light
from bm_scene_roofs_sea import crowns, heap, in_wind, middle
from bm_scene_roofs_sky import BARS, CARRIED, carried, haze, sky
from bm_scene_roofs_stir import fringe, motes as window_motes, rope
from bm_scene_roofs_under import arcade
from bm_scene_roofs_walls import balusters, blind_window, pier
from bm_scene_roofs_water import breathing, crumbs, edge, glints, posts
from bm_scene_roofs_strewn import strewn
from bm_scene_roofs_tools import crowbars
from bm_scene_roofs_weak import end_of_ridge, ridge, weak

FOLDER = 'backdrops/beng-mealea'

LAYERS = {
    'roofs-sky': lambda: sky(BARS),
    'roofs-clouds': lambda: carried(CARRIED),
    'roofs-heap': lambda: in_wind(heap),
    'roofs-haze': haze,
    'roofs-forest-west': lambda: in_wind(middle, 0, 500),
    'roofs-forest-east': lambda: in_wind(middle, 500, 1000),
    'roofs-crowns': crowns,
    'roofs-front-branch': bough,
    'roofs-front-tip': lambda: bough(True),
    'roofs-front-gable': lambda: foot_of_screen(gable()),
}


def foot_of_screen(picture):
    out = Image.new('RGBA', (picture.width, 216))
    out.alpha_composite(picture, (0, 216 - picture.height))

    return out


# stones of the vault where they came down: [left, top, right, foot, how far each leans]
DRY = ((10, 1, 26, 12, 0.05), (0, 7, 15, 18, 0.14), (17, 8, 36, 18, -0.08))
WET = ((2, 5, 15, 17, 0.12), (13, 2, 27, 17, -0.05), (26, 8, 36, 17, 0.1))

DRESS = {
    'gallery': lambda: back_wall().crop((0, 88, 480, 216)),
    'gallery-floor': gallery_floor,
    'camp-floor': camp_floor,
    'hall': hall,
    'climb': climb,
    'rubble-arcade': lambda: rubble(146, 4),
    'fig': fig,
    'arcade': arcade,
    'last-gallery': bay,
    'last-edge': edge,
    'last-posts': posts,
    'end': roof_end,
    'heel': heel,
    'end-west': lambda: roof_end('l', 9),
    'end-torn': torn_end,
    'lit-eave': lit_eave,
    'cap-east': end_of_ridge,
    'drift': drift,
    'stones-dry': lambda: shaded_stones(DRY, (38, 18), 8),
    'stones-wet': lambda: shaded_stones(WET, (40, 18), 3, 14),
    'balusters': balusters,
    'blind-window': blind_window,
    'pier': pier, 'crowbars': crowbars,
    'joint-wall': joint_wall,
    'first-wall': first_wall,
    'second-wall': second_wall,
    'over-ledge': over_ledge,
    'squeezed': squeezed,
    'finials-3': lambda: finials(0, 3),
    'finials-4': lambda: finials(2, 6),
}
FRAMED = {
    'weak': weak, 'ridge': lambda: [strewn(beat) for beat in ridge()], 'rope': rope, 'motes': window_motes,
    'cold-fringe': lambda: fringe(26), 'low-fringe': lambda: fringe(17, True, 1), 'day-fringe': lambda: fringe(30, False),
    'tuft': lambda: tuft(0), 'tall-tuft': lambda: tuft(1),
    'bough': boughs, 'krama': krama, 'lean-to': lean_to, 'tarp': tarp, 'watch-cloth': over_the_watch,
    # for where the roof is lower: what does not end 24 rows clear of the floor under it is not hung at all
    'cold-fringe-16': lambda: fringe(16),
    'taro': taro, 'creeper': creeper, 'glints': glints, 'crumbs': crumbs, 'pot': cooking,
    'crown-near': lambda: tossing('fig_crown', 108, 'NEAR_LEAF', True),
    'crown-lean': leaning_giant,
}
RIDE = {
    'hole': lambda: cuts()[0], 'way': lambda: cuts()[1], 'foot': lambda: cuts()[2],
    'debris-near': lambda: debris(3, NEAR), 'debris-far': lambda: debris(8, FAR),
    # what he stands on once the ridge has gone
    'gone': lambda: None,
    'dust': collapse, 'motes': motes, 'her': her, 'pour': pour, 'spill': spill,
}
LIGHTS = {'ridge-light': ridge_light, 'gate-bars': bars, 'sill-light': sill_light, 'blades': breathing}
DECKS = {'watch': watch, 'tower': tower, 'held-stone': held_stone, 'trunk': fallen_trunk}


# what has shade, mist or a contact shadow in it
SOFT = {'roofs-fig', 'roofs-crowbars', *(f'roofs-tarp-{beat}' for beat in range(6)), *(f'roofs-pot-{beat}' for beat in range(8)), *(f'fall-dust-{beat}' for beat in range(4)), 'roofs-haze', *(f'roofs-{kind}tuft-{i}' for kind in ('', 'tall-') for i in range(4))}


# a wall with a lamp, the day and the evening on it has a ramp for each
MANY = {'roofs-gallery': 128, 'roofs-gallery-floor': 56, 'roofs-camp-floor': 48, 'roofs-hall': 64, 'roofs-last-gallery': 72, 'roofs-last-edge': 64}


def written(name, picture, most=48):
    most = MANY.get(name.split('/')[-1], most)
    save(picture, f'{FOLDER}/{name}.png', most, soft=name.startswith('fx/') or name.split('/')[-1] in SOFT)
    print(name, picture.size)


def in_layers(name, made):
    """A layer, and what of it moves in the wind as a picture of its own."""
    if isinstance(made, tuple):
        made, flow, top = made
        written(f'{name}-wind', flow)
        print(name, 'moves from row', top)

    written(name, made)


def ridden(name, made):
    """A picture of the fall, the beats of one that moves, or one with nothing on it."""
    if made is None:
        Image.new('RGBA', (2, 2)).save(BACKDROPS / f'ride/fall-{name}.png')
    elif isinstance(made, list):
        for beat, picture in enumerate(made):
            written(f'ride/fall-{name}-{beat}', picture, 64)
    else:
        written(f'ride/fall-{name}', made, 96)


def every():
    for name, make in LAYERS.items():
        yield name, lambda make=make, name=name: in_layers(name, make())

    for name, make in DRESS.items():
        yield name, lambda make=make, name=name: written(f'dress/roofs-{name}', make())

    for name, make in FRAMED.items():
        yield name, lambda make=make, name=name: [
            written(f'dress/roofs-{name}-{i}', picture) for i, picture in enumerate(make())]

    for name, make in RIDE.items():
        yield f'fall-{name}', lambda make=make, name=name: ridden(name, make())

    for name, make in LIGHTS.items():
        yield name, lambda make=make, name=name: written(f'fx/roofs-{name}', make())

    for name, make in DECKS.items():
        yield name, lambda make=make, name=name: written(f'decks/roofs-{name}', make())


if __name__ == '__main__':
    for name, write in every():
        if len(sys.argv) < 2 or name in sys.argv[1:]:
            write()
