"""Cuts the scenery layers of the Shrine Cave, the Deep and the Five Towers into the game's backdrop.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_layers_cave.py [shrine] [deep] [towers]
"""
import sys
from importlib import import_module

ZONES = ('shrine', 'deep', 'towers')

for zone in sys.argv[1:] or ZONES:
    import_module(f'pb_layers_cave_{zone}').build()
    print(zone, flush=True)
