"""Cuts the scenery layers of the Island into `assets/backdrops/neak-pean/` (the Four Pools' are
np_zone_pools.py's, the Conduit's np_zone_conduit.py's). Run from this folder:

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_layers_temple.py [isle]
"""
import sys
from importlib import import_module

from np_layers_temple_kit import written

ZONES = {
    'isle': ['np_zone_island'],
}


def main(zones):
    for zone in zones or ZONES:
        for module in ZONES[zone]:
            written(import_module(module).layers())


if __name__ == '__main__':
    main(sys.argv[1:])
