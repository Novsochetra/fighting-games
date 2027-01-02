"""Lays zone 2, the Floating Market, in Pixelize Scenes. `python zone-2-market.py [the scene's number to lay it again]`"""
import sys

from ts_lay import Zone, lay

# name of the picture, left edge, row its foot stands on
STANDING = []
ON_TOP = []
FLOATING = [
    ('raft-long', -8, 206), ('lantern-pole', 213, 178), ('lamps', 117, 128), ('stall', 10, 178), ('crates', 142, 177),
    ('mangoes', 36, 166), ('crabs', 70, 166), ('raft-high', 249, 206), ('cat-sits', 267, 123), ('hats', 307, 123),
    ('barge', 362, 210), ('noodle-boat', 708, 208),
    ('raft-long turned', 866, 206), ('plate', 896, 178), ('dog', 874, 178), ('hens', 1052, 178),
]
IN_FRONT = [('plants', 232, 217), ('plants turned', 790, 217)]
HERO = [(60, 101), (128, 176), (176, 128), (290, 122), (420, 112), (480, 175), (588, 175), (750, 145), (1036, 176)]

if __name__ == '__main__':
    lay(Zone(
        name='Zone 2, Floating Market (design)', art='market', lake='ts_market_lake.py', wide=1104,
        colour_set='', has_ground=False, middle_speed=0.3, middle_row=118,
        standing=STANDING, on_top=ON_TOP, floating=FLOATING, in_front=IN_FRONT, hero=HERO,
        looks=[0, 180, 336, 560, 720],
    ), sys.argv[1:])
