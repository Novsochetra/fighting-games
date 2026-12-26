"""The pictures of Baray's Edge that are its own, into assets/backdrops/neak-pean/.

    cd concepts/stages/neak-pean/scripts
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_edge.py [name ...]
"""
import sys

import np_water_edge as water
import np_zone_edge_bank as bank
import np_zone_edge_bund as bund
import np_zone_edge_ditch as ditch
import np_zone_edge_ditch_water as ditch_water
import np_zone_edge_dyke as dyke
import np_zone_edge_flames as flames
import np_zone_edge_front as front
import np_zone_edge_ground as ground
import np_zone_edge_grove as grove
import np_zone_edge_hut as hut
import np_zone_edge_lake as lake
import np_zone_edge_land as land
import np_zone_edge_landing as landing
import np_zone_edge_leaves as leaves
import np_zone_edge_light as light
import np_zone_edge_mirror as mirror
import np_zone_edge_props as props
import np_zone_edge_shade as shade
import np_zone_edge_sky as sky
import np_zone_edge_sluice as sluice
import np_zone_edge_things as things
import np_zone_edge_walks as walks
from np_art import save

PICTURES = {
    'edge-plate': sky.plate,
    'edge-haze': mirror.haze,
    'edge-mid': lake.mid,
    'edge-near': lake.near,
    'edge-fields': land.fields,
    'edge-grove': grove.grove,
    'edge-ditch': ditch.ditch,
    'dress/ed-land': ground.land,
    'edge-front': front.front,
    'decks/npEdgeSluice128': sluice.sluice,
    'dress/ed-sill': sluice.sill,
    **hut.PICTURES,
    **ditch_water.FRAMES,
    **light.FRAMES,
    **leaves.FRAMES,
    **things.FRAMES,
    **dyke.PICTURES,
    # after the dyke, whose kerbs hold it
    **water.FRAMES,
    **bank.FRAMES,
    **bund.PICTURES,
    **landing.PICTURES,
    **props.PICTURES,
    **walks.PICTURES,
    # after the dyke, whose own bricks and turf they light
    **flames.PICTURES,
    # last, as it gives back what the others have painted
    **shade.PICTURES,
}


if __name__ == '__main__':
    for name in sys.argv[1:] or PICTURES:
        out = save(PICTURES[name](), f'{name}.png')
        print(out.name, out.stat().st_size)
