"""The Ravine's own pictures, for its zone: the gorge past the rims and through every hole in them, the far
plain under its arch, its own broken tower on its terrace, what lies nearest, the rope bridge and the pieces of its
dressing.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_ravine.py [gorge arch roof eyes prasat promise front bridge planks lookout dress cover teeth]
"""
import sys

from sp_art import GAME, save
from sp_dress_kit import write
from sp_layers_west_kit import finished, folded
import sp_zone_ravine_day as day
import sp_zone_ravine_den as den
import sp_zone_ravine_ends as ends
import sp_zone_ravine_exit as way_out
import sp_zone_ravine_faces as faces
import sp_zone_ravine_growth as growth
import sp_zone_ravine_hems as hems
import sp_zone_ravine_jambs as jambs
import sp_zone_ravine_lamps as lamps
import sp_zone_ravine_lookout as lookout
import sp_zone_ravine_lookout_wall as lookout_wall
import sp_zone_ravine_monitor as monitor
import sp_zone_ravine_small as small
import sp_zone_ravine_snag as snag
import sp_zone_ravine_splits as splits
import sp_zone_ravine_stir as stir
import sp_zone_ravine_stones as stones
import sp_zone_ravine_wash as wash
import sp_zone_ravine_works as works
from sp_zone_ravine_arch import arch_view
from sp_zone_ravine_bridge import loose_length, rope_bridge
from sp_zone_ravine_front import corner_front
from sp_zone_ravine_gorge import gorge
from sp_zone_ravine_prasat import prasat, thorns
from sp_zone_ravine_promise import fig_far
from sp_zone_ravine_roof import eyes, far_roof
from sp_zone_ravine_teeth import teeth

# everything it dresses itself with
PARTS = (
    stones, works, stir, faces, lamps, jambs, growth, hems, splits, wash, way_out, small, monitor, snag, lookout,
    lookout_wall, ends, den, day,
)


def planks():
    made = folded(loose_length(), 16)
    made.save(GAME / 'sprites/lake/sambor-prei-kuk-planks.png', optimize=True)

    return made


def lookout_deck():
    made = folded(lookout.lookout(), 16)
    save(made, 'backdrops/sambor-prei-kuk/decks/sp-ra-lookout-64.png', 16)

    return made


def cover():
    made = stones.boulders()
    write({'hide-boulders': made})

    return made


def dress():
    made = {name: one for part in PARTS for name, one in part.build().items()}
    write(made)
    write({name: glow() for name, glow in lamps.GLOWS.items()}, 'fx')

    return next(iter(made.values()))


MAKERS = {
    'prasat': lambda: finished(prasat(), 'ravine-prasat', keep=thorns()),
    'roof': lambda: finished(far_roof(), 'ravine-far-roof', colours=16),
    'eyes': lambda: finished(eyes(), 'ravine-eyes', colours=16),
    'gorge': lambda: finished(gorge(), 'ravine-gorge', colours=40),
    'arch': lambda: finished(arch_view(), 'ravine-arch-view'),
    'promise': lambda: finished(fig_far(), 'ravine-fig-far', colours=28),
    'front': lambda: finished(corner_front(), 'ravine-corners', top=150),
    'bridge': lambda: finished(rope_bridge(), 'ravine-rope-bridge'),
    'planks': planks,
    'lookout': lookout_deck,
    'dress': dress,
    'cover': cover,
    'teeth': teeth,
}

if __name__ == '__main__':
    for name in sys.argv[1:] or MAKERS:
        print(name, MAKERS[name]().size)
