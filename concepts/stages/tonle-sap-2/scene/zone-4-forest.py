"""Lays zone 4, the Drowned Forest, in Pixelize Scenes. `python zone-4-forest.py [the scene's number to lay it again]`"""
import sys

from ts_lay import Zone, lay

# name of the picture, left edge, row its foot stands on
STANDING = [('snag', 86, 206)]
ON_TOP = [
    ('fern', 20, 161), ('hull', 1044, 154), ('mushrooms', 232, 153),
    ('fern turned', 744, 169),
]
FLOATING = [('tree', 296, 255), ('owl', 126, 82), ('knee', 102, 206), ('bridge', 788, 205), ('turtles', 556, 214)]
IN_FRONT = [('plants', 250, 214), ('plants turned', 700, 214)]
HERO = [(60, 159), (160, 158), (236, 151), (420, 171), (380, 64), (500, 103), (600, 171), (748, 167), (930, 190), (1076, 151)]

if __name__ == '__main__':
    lay(Zone(
        name='Zone 4, Drowned Forest (design)', art='forest', lake='ts_forest_lake.py', wide=1248,
        colour_set='Tonle Sap zone 4 near', middle_row=None,
        standing=STANDING, on_top=ON_TOP, floating=FLOATING, in_front=IN_FRONT, hero=HERO,
        water_rows=(172, 198), looks=[0, 180, 330, 560, 720, 864],
    ), sys.argv[1:])
