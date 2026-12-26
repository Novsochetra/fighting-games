"""Builds every picture of the Conduit that is its own. Run from this folder:

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_conduit.py [kit|stone|layers|dress|light|falls|small ...]
"""
import sys

import np_water_conduit as runnel
import np_zone_conduit_caustics as caustics
import np_zone_conduit_carved as carved
import np_zone_conduit_day as day
import np_zone_conduit_falls as falls
import np_zone_conduit_flames as flames
import np_zone_conduit_fore as fore
import np_zone_conduit_grit as grit
import np_zone_conduit_halls as halls
import np_zone_conduit_kit as kit
import np_zone_conduit_life as life
import np_zone_conduit_roothall as roothall
import np_zone_conduit_stone as stone
import np_zone_conduit_things as things
import np_zone_conduit_wall as wall
import np_zone_conduit_wood as wood
from np_art import save
from np_water_tools import keep_all


def saved(folder, made):
    for name, picture in made.items():
        save(picture, f'{folder}{name}.png')


def stones():
    """The road's stone: after a change of the vault run np_rides.py hoist too."""
    saved('dress/', stone.build())


def layers():
    saved('', {**wall.layers(), **halls.layers(), **fore.layers()})


def dressing():
    saved('dress/', {**roothall.build(), **things.build(), **life.build(), **wood.dress()})
    saved('decks/', {**wood.decks(), **carved.decks()})


def lights():
    for part in (caustics, day, grit):
        keep_all(part.build())


def waters():
    for part in (falls, runnel):
        keep_all(part.build())


def small():
    """What the candles and the lamp on the shelf throw round them."""
    keep_all(flames.build())


PARTS = {'kit': lambda: saved('', kit.build()), 'stone': stones, 'layers': layers, 'dress': dressing, 'light': lights,
         'falls': waters, 'small': small}

if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        PARTS[part]()
        print(part)
