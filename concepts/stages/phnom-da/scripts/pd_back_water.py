"""Builds the plates and the back and front layers of the Drowned Fields, the Old Canal and the
Stilt Village into assets/backdrops/phnom-da/.

    ~/flux3-env/bin/python pd_back_water.py [layer ...]
"""
import sys

from pd_art import save
from pd_back_water_canal import canal_far
from pd_back_water_fields import fields_far
from pd_back_water_groves import grove_bridge, grove_landing, grove_levee
from pd_back_water_sky import plate
from pd_back_water_village import (village_far, village_fronds, village_front, village_houses,
                                   village_mid, village_near, village_smoke)
from pd_back_water_village_storm import gloom

LAYERS = {
    'sky-fields': lambda: plate('sky-fields'),
    'sky-rain': lambda: plate('sky-rain'),
    'fields-far': fields_far,
    'grove-levee': grove_levee,
    'canal-far': canal_far,
    'grove-landing': grove_landing,
    'village-far': village_far,
    'village-mid': village_mid,
    'village-smoke': village_smoke,
    'village-fronds': village_fronds,
    'village-houses': village_houses,
    'village-near': village_near,
    'village-front': village_front,
    'village-gloom': gloom,
    'grove-bridge': grove_bridge,
}

if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        picture = LAYERS[name]()
        print(save(picture, f'{name}.png'), picture.size)
