"""The Cave's own pictures, zone 5 of Phnom Da: its layers, and the pieces that stand on its road.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 concepts/stages/phnom-da/scripts/pd_zone_cave.py [name ...]
"""
import sys

import pd_painted_bats as bats
import pd_painted_beasts as beasts
import pd_zone_cave_adrift as adrift
import pd_zone_cave_arch as arch
import pd_zone_cave_back as back
import pd_zone_cave_basin as basin
import pd_zone_cave_brow as brow
from pd_zone_cave_buff import buffed, day_lit, rooted
import pd_zone_cave_cell as cell
import pd_zone_cave_covers as covers
import pd_zone_cave_damp as damp
import pd_zone_cave_day as day
import pd_zone_cave_front as front
from pd_zone_cave_fx import LIGHT
import pd_zone_cave_gallery as gallery
import pd_zone_cave_hall as hall
import pd_zone_cave_green as green
import pd_zone_cave_hearth as hearth
import pd_zone_cave_heap as heap
import pd_zone_cave_hoist as hoist
import pd_zone_cave_kit as rock_kit
import pd_zone_cave_landing as landing
import pd_zone_cave_life as life
import pd_zone_cave_slab as slab
import pd_zone_cave_stone as stone
import pd_zone_cave_things as things
import pd_zone_cave_top as top
import pd_zone_cave_water as water
import pd_zone_cave_wild as wild
from PIL import Image

from pd_art import save
from pd_hill_kit import flipped
from pd_kit_atlas import atlas
from pd_kits import hanging, in_ramps

# the rain down the hole he fell by, off the red stones of its rim: strands as (middle at the top, at the foot, width at
# the top, at the foot, how broken), spreading as they fall
POUR = [(9, 9, 4, 11, 0.55), (12, 19, 3, 8, 0.62), (15, 25, 2, 5, 0.7)]
THREAD = [(11, 8, 2, 6, 0.6), (13, 13, 1, 3, 0.75)]

LAYERS = {'cave-gallery': gallery.gallery, 'cave-gallery-lake': gallery.shine, 'cave-gallery-live': gallery.live,
          'cave-hall': hall.hall, 'cave-vault': back.vault, 'cave-shore': back.shore,
          'cave-rocks': front.front}

DRESS = {
    'cave-heap': heap.heap,
    'cave-basin': basin.basin,
    'cave-slab': slab.slab,
    **{f'cave-fire-{frame}': lambda frame=frame: hearth.fire(frame) for frame in range(4)},
    **{f'cave-lamp-{frame}': lambda frame=frame: hearth.lamp(frame) for frame in range(4)},
    **{f'cave-gecko-{frame}': lambda frame=frame: beasts.gecko(frame) for frame in range(2)},
    'cave-chimney': top.chimney,
    'cave-cell': cell.cell,
    'cave-stalagmites': covers.stalagmites,
    **{f'cave-run-{kind}': lambda kind=kind: covers.weathered(f'cave-flow-{kind}') for kind in range(4)},
    'cave-frond-1': lambda: flipped(covers.weathered('cave-fern')),
    'cave-sledge': covers.sledge,
    'cave-arch': arch.arch,
    'cave-hollow': arch.hollow,
    # the roof's edge over the tiles' steps, and the stones that break the piers' sides
    **{name: lambda name=name: brow.brow(name) for name in brow.BROWS},
    **{f'cave-knob-{hand}{kind}': lambda kind=kind, hand=hand: brow.knob(kind, hand == 'r') for hand in 'lr' for kind in range(3)},
    # under the upper shelf by the cell and the raiders' perch by the hoist
    'cave-ledge-0': lambda: arch.ledge(376, 104, 50, 271, [(0, 1), (7, 4), (12, 3), (17, 8), (22, 9), (26, 7), (31, 13), (36, 12), (40, 17), (45, 16), (49, 19)]),
    'cave-ledge-1': lambda: arch.ledge(1096, 88, 48, 275, [(0, 0), (14, 1), (26, 3), (36, 9), (47, 13)]),
    'cave-end': arch.left_end,
    'cave-crack-day': day.crack,
    'cave-pillar-0': lambda: day_lit(buffed(stone.pillar(430, 118), 40)),
    'cave-pillar-2': lambda: buffed(stone.pillar(150, 44, flip=True), 42),
    'cave-spire-0': lambda: buffed(stone.spires(26, 34, [(8, 18, 4.2), (18, 14, 4), (13, 33, 5)], 1), 44),
    'cave-spire-2': lambda: buffed(stone.spires(11, 12, [(5, 11, 3.4)], 4), 46),
    'cave-veil-0': lambda: buffed(stone.veil(46, 34, 11), 47),
    'cave-veil-1': lambda: buffed(stone.veil(30, 44, 12), 48),
    'cave-veil-2': lambda: buffed(stone.veil(22, 24, 13), 49),
    'cave-cascade': lambda: buffed(stone.cascade(78, 94, 27), 50),
    'cave-veil-3': lambda: buffed(stone.veil(40, 50, 15), 51),
    'cave-hoist-recess': top.shaft_recess,
    'cave-hoist-lip': hoist.lip,
    **{f'cave-skybat-{frame}': lambda frame=frame: bats.sky_bat(frame) for frame in range(bats.SKY_FRAMES)},
    'cave-rust-0': lambda: stone.rust(22, 40, 3),
    'cave-rust-1': lambda: stone.rust(30, 58, 9),
    'cave-rust-2': lambda: stone.rust(14, 26, 5),
    **{f'cave-boat-{frame}': lambda frame=frame: things.boat(frame) for frame in range(4)},
    **{f'cave-pour-{frame}': lambda frame=frame: water.pour((34, 126), POUR, frame, 31) for frame in range(4)},
    **{f'cave-thread-{frame}': lambda frame=frame: water.pour((18, 122), THREAD, frame, 37) for frame in range(4)},
    **{f'cave-drop-{size}-{frame}': lambda frame=frame, size=size: water.drop(frame, size)
       for size, count in ((26, 4), (52, 6), (62, 6), (70, 6)) for frame in range(count)},
    **{f'cave-bat-{frame}': lambda frame=frame: bats.bat(frame) for frame in range(5)},
    **{f'cave-flock-{frame}': lambda frame=frame: bats.flock(frame) for frame in range(8)},
    **{f'cave-green-{kind}-{stir}': lambda kind=kind, stir=stir: green.green(kind, stir) for kind in range(3) for stir in range(2)},
    'cave-boss': damp.boss,
    **{f'cave-weep-{frame}': lambda frame=frame: damp.weep(frame) for frame in range(4)},
    **{f'cave-rift-{frame}': lambda frame=frame: damp.rift(frame) for frame in range(4)},
    **{name: lambda name=name: damp.skirt(name) for name in damp.SKIRTS},
    'cave-veil-4': lambda: rooted(buffed(stone.veil(34, 66, 16), 52), 53),
    'cave-veil-5': lambda: rooted(buffed(stone.veil(28, 34, 21), 54, 0.02), 56, 7),
    'cave-veil-6': lambda: rooted(buffed(stone.veil(42, 38, 23), 55, 0.02), 57, 7),
    'cave-caps': wild.mushrooms,
    **{f'cave-rat-{frame}': lambda frame=frame: beasts.rat(frame) for frame in range(2)},
    **{f'cave-rat-off-{frame}': lambda frame=frame: beasts.rat_off(frame) for frame in range(len(beasts.FLIGHT))},
    'cave-roots-1': lambda: life.roots(10, 24, [(3, 22), (6, 15), (7, 24)], 4),
}

# laid over the zone's top on the rides that come and go through it
RIDE = {'cave-roof': top.join, 'cave-landing': landing.landing_roof,
        **{f'cave-adrift-{frame}': lambda frame=frame: adrift.adrift(frame) for frame in range(4)}}


def build_kit(name, top):
    parts = rock_kit.kit(top)
    for part, picture in (('kit', in_ramps(atlas(parts), rock_kit)), ('fill', Image.fromarray(parts['fill'])),
                          ('fringe', hanging(parts['fringe']))):
        print(save(picture, f'{part}-pd-{name}.png').name)


def main(names):
    if not names or 'kit' in names:
        build_kit('cave-rock', rock_kit.grit_top)
        build_kit('cave-silt', rock_kit.silt_top)

    places = {name: f'{folder}{name}.png'
              for folder, group in (('', LAYERS), ('dress/', DRESS), ('fx/', LIGHT), ('ride/', RIDE)) for name in group}
    for name, draw in {**LAYERS, **DRESS, **LIGHT, **RIDE}.items():
        if not names or any(name.startswith(each) for each in names):
            print(save(draw(), places[name]).name)


if __name__ == '__main__':
    main(sys.argv[1:])
