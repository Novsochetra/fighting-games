"""The two rides' pictures, into `assets/backdrops/neak-pean/ride/`. Seeded: a run gives the same
bytes.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_rides.py [hoist well ...]"""
import sys

import np_rides_bucket
import np_rides_craft
import np_rides_drum
import np_rides_flames
import np_rides_hoist
import np_rides_light
import np_rides_near
import np_rides_pit
import np_rides_raft
import np_rides_spills
import np_rides_throat
import np_rides_water
import np_rides_well
import np_water_overflow
import np_water_rides
import np_water_tide
from np_touch import TOUCH, asset_of, lay_again

# which part each picture is, the hoist's ride first
PARTS = {
    'pit': np_rides_pit, 'hoist': np_rides_hoist, 'craft': np_rides_craft, 'bucket': np_rides_bucket,
    'well': np_rides_well, 'raft': np_rides_raft, 'throat': np_rides_throat, 'drum': np_rides_drum,
    'near': np_rides_near, 'flames': np_rides_flames, 'light': np_rides_light, 'water': np_rides_water,
    'spills': np_rides_spills, 'overflow': np_water_overflow, 'flood': np_water_rides, 'tide': np_water_tide,
}


def main(names):
    for name in names or PARTS:
        PARTS[name].build()

    lay_again(asset_of(note) for note in sorted(TOUCH.glob('backdrops__neak-pean__ride__*.json')))


if __name__ == '__main__':
    main(sys.argv[1:])
