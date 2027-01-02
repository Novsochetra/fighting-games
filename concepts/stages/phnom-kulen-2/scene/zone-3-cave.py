"""Zone 3, Behind the Falls. `python zone-3-cave.py <scratch folder> [scene [number]]`"""
import sys

from pk_lay import Zone, run

FLOORS = [
    # in at the mouth, and down to the foot of the stone tower
    (0, 144), (64, 160), (96, 176), (128, 192),
    # up to the plank bridge, its ledge, and the pit under it
    (416, 176), (432, 160), (512, 200), (640, 184), (672, 160), (736, 144),
    # the low tunnel, and out to the last window
    (832, 160), (1008, 168), (1040, 176), (1104, 168),
]
BLOCKS = [
    (0, 64, 0, 56), (64, 144, 0, 40), (144, 432, 0, 24), (432, 512, 0, 40), (512, 704, 0, 24), (704, 800, 0, 40), (800, 864, 0, 24), (864, 960, 0, 16), (960, 1024, 0, 24),
    (1024, 1152, 0, 40),
    (832, 864, 88, 104), (864, 976, 80, 104), (976, 1008, 96, 104),
]
BACKS = [(848, 992, 104, 160)]
WATERS = [(512, 640, 184)]
HAZE = [
    ('haze-drip', 20, 122), ('haze-spire', 120, 190), ('haze-drip-small', 190, 60), ('haze-drip turned', 400, 124), ('haze-spire-small', 480, 184),
    ('haze-spire turned', 620, 190), ('haze-drip', 560, 118), ('haze-drip-small turned', 720, 62), ('haze-spire', 330, 190),
]
BEHIND = [
    ('tower', 150, 194), ('spire-1', 436, 178), 
    ('spire-2', 742, 146), ('flowstone', 560, 203), ('plank-bridge', 462, 162), ('spire-1 turned', 1060, 178), ('spire-3', 620, 202),
]
ON_TOP = [
    ('roots-long', 70, 96), ('drip-2', 92, 78), ('drip-3', 456, 80), ('drip-4', 520, 46), ('drip-1', 748, 138), ('drip-5', 830, 36),
    ('drip-4', 880, 38), ('drip-2 turned', 1024, 80), ('roots', 1000, 54),
    ('pale-fern', 40, 146), ('rubble', 110, 194), ('crate', 336, 194), ('lamp', 372, 194), ('rope', 404, 194), ('pale-fern-low', 300, 194),
    ('pale-fern-tall', 752, 146), ('seam', 884, 162), ('frame', 832, 162), ('frame turned', 929, 162), ('spire-3', 1034, 178), ('shelf-mushrooms', 1100, 178), ('drip-1', 590, 120), ('drip-3 turned', 640, 62),
    ('pale-fern', 1120, 170), ('bat-hangs', 260, 46), ('frog', 590, 175),
]
IN_FRONT = []
HERO = [(30, 144), (140, 192), (210, 131), (230, 72), (350, 82), (420, 192), (560, 145), (620, 200), (780, 144), (926, 160), (926, 80), (1086, 176)]

if __name__ == '__main__':
    run(Zone(
        name='Zone 3, Behind the Falls', art='cave', wide=1152, tile_set=30, colour_set='Phnom Kulen zone 3 ground',
        floors=FLOORS, blocks=BLOCKS, backs=BACKS, behind=[(0.3, HAZE), (1, BEHIND)], on_top=ON_TOP, in_front=IN_FRONT, hero=HERO,
        waters=WATERS, far_from=30,
        hangs=('roots', 'roots-long', 'drip-1', 'drip-2', 'drip-3', 'drip-4', 'drip-5', 'seam', 'bat-hangs', 'frog'),
    ), sys.argv[1:])
