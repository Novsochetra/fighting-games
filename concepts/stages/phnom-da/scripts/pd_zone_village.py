"""The stilt village's own art, drawn for its spec (`21-phnom-da-village.js`): the houses, roofs and
stalls the fight runs over and under. Run with `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3`; the same pictures each time.

    pd_zone_village.py [look.png]
"""
import sys

import numpy as np

from pd_art import save, sheet
from pd_painted_birds import VILLAGE_BIRDS
from pd_zone_village_floors import FLOORS
from pd_zone_village_homes import headman_house, headman_vine
from pd_zone_village_hung import HUNG
from pd_zone_village_houses import hearth_fire, long_roof, long_wall
from pd_zone_village_lamps import LAMPS
from pd_zone_village_landing import LANDING
from pd_zone_village_life import LIFE
from pd_zone_village_market import fish_rack, goods
from pd_zone_village_matter import picture
from pd_zone_village_net import lift_net
from pd_zone_village_posts import POSTS
from pd_zone_village_raid import RAID
from pd_zone_village_small import lamp_post, low_table, rail
from pd_zone_village_spouts import SPOUTS
from pd_zone_village_stage import STAGES, crane
from pd_zone_village_stall import awning
from pd_zone_village_steps import STEPS
from pd_zone_village_ties import TIES
from pd_zone_village_jars import wet_jars
from pd_zone_village_wares import cast_net, mooring, raft, spirit_pile, tray
from pd_zone_village_water import brace, duck_house, shed_back, strut
from pd_zone_village_wind import WIND
from pd_zone_village_wreck import WRECK

DECKS = {
    'pdLongRoof': long_roof,
    'pdAwning80': awning,
    'pdDuckHouse': duck_house,
    'pdBambooRaft': raft,
    **STAGES,
}

DRESS = {
    'long-wall': long_wall,
    **VILLAGE_BIRDS,
    'headman': headman_house,
    'goods': goods,
    'fish-rack': fish_rack,
    'shed-back': shed_back,
    'brace-48': lambda: brace(48, 40),
    'strut-r': strut,
    'strut-l': lambda: strut()[:, ::-1],
    'rail-32': lambda: rail(32),
    'lamp-post': lamp_post,
    'crane': crane,
    'low-table': low_table,
    **FLOORS,
    **HUNG,
    **LAMPS,
    **LANDING,
    **LIFE,
    **POSTS,
    **RAID,
    **SPOUTS,
    **STEPS,
    **TIES,
    **WIND,
    **WRECK,
    'tray': tray,
    'cast-net': cast_net,
    'spirit-pile': spirit_pile,
    'mooring': mooring,
    'hide-jars-wet': wet_jars,
    **{f'headman-vine-{i}': (lambda frame=i: headman_vine(frame)) for i in range(3)},
    **{f'hearth-{i}': (lambda frame=i: hearth_fire(frame)) for i in range(4)},
    **{f'lift-net-{i}': (lambda dip=dip: lift_net(dip)) for i, dip in enumerate((0, 1, 2))},
}


def main():
    drawn = {
        **{f'decks/{name}.png': draw() for name, draw in DECKS.items()},
        **{f'dress/village/{name}.png': draw() for name, draw in DRESS.items()},
    }
    pictures = {path: picture(np.ascontiguousarray(pixels)) for path, pixels in drawn.items()}
    for path, drawing in pictures.items():
        save(drawing, path)

    if len(sys.argv) > 1:
        print(sheet(list(pictures.values()), sys.argv[1], 3, 4))


if __name__ == '__main__':
    main()
