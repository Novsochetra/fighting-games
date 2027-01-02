"""A zone's design as the game's own lists, to paste into its scene and its dress: big pieces by their top row, small ones
by the row under their foot.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_scene_lists.py zone-1-trail
"""
import sys

from PIL import Image

from pk_art import MISSION
from pk_design import zone_of


def written(name):
    return name.replace(' ', '-')


def listed(title, pieces):
    print(f'const {title} = [')
    for name, x, row in pieces:
        print(f"  ['{written(name)}', {x}, {row}],")
    print('];')


def by_top(art, pieces):
    return [(name, x, foot - Image.open(MISSION / f"art/{art}/{name.split(' ')[0]}.png").height) for name, x, foot in pieces]


if __name__ == '__main__':
    zone = zone_of(sys.argv[1])
    for speed, pieces in zone.behind:
        listed('BEHIND' if speed == 1 else f'AT {speed}', by_top(zone.art, pieces))
    listed('DRESS', zone.on_top)
    listed('IN_FRONT', by_top(zone.art, zone.in_front))
    print('FLOORS', zone.floors, '\nBLOCKS', zone.blocks, '\nBACKS', zone.backs, '\nWATERS', zone.waters, '\nFAR', zone.far_from)
