"""Lays zone 3, the Boat Chase, in Pixelize Scenes. `python zone-3-chase.py [the scene's number to lay it again]`"""
import sys

from ts_lay import Zone, lay

# name of the picture, left edge, row its foot stands on
# the first trees of the Drowned Forest close the lake
STANDING = [('platform', 440, 204), ('forest-snag turned', 1510, 206)]
ON_TOP = []
FLOATING = [
    ('market-raft', -46, 206),
    ('longboat', 190, 206), ('rowing-boat', 596, 208), ('cargo-boat', 700, 212), ('tyres', 800, 184), ('can-red', 912, 184),
    ('buoy', 978, 208), ('ship', 1034, 219), ('chest', 1254, 172), ('lantern', 1237, 172),
    ('mine', 1350, 213), ('fish-fence', 1446, 206), ('raider-ram', 1378, 210), ('log', 1482, 208),
    ('forest-knee', 1540, 206),
]
IN_FRONT = []
HERO = [(120, 176), (300, 192), (500, 152), (640, 196), (840, 121), (760, 183), (1068, 171), (1214, 115), (1290, 171), (1420, 190), (1520, 192), (1598, 158)]

if __name__ == '__main__':
    lay(Zone(
        name='Zone 3, Boat Chase (design)', art='chase', lake='ts_chase_lake.py', wide=1632,
        colour_set='', has_ground=False, middle_speed=0.3, middle_row=119,
        standing=STANDING, on_top=ON_TOP, floating=FLOATING, in_front=IN_FRONT, hero=HERO,
        water_rows=(172, 198), looks=[20, 420, 660, 990, 1248],
    ), sys.argv[1:])
