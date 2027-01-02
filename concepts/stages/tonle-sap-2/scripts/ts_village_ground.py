"""The Stilt Village's ground for the tile maker: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_village_ground.py`"""
from ts_ground_cut import Ground, write_cuts

VILLAGE = Ground(
    'village',
    straw=(880, 150, 1536, 300), flat=(28, 43, 37), rows=(350, 690), under=(195, 560),
    deep={'multiply': (0.84, 0.78, 0.68), 'saturation': 0.85},
    tones={
        # the honey light on the tops takes most of a slab once it is small, so the top is a little greyer than painted
        'block': {'multiply': (1, 0.98, 0.9), 'saturation': 0.82},
        'top': {'multiply': (1.04, 1.01, 0.92), 'saturation': 0.82},
        'earth': {'multiply': (1, 0.94, 0.82), 'saturation': 0.85},
        'under': {'multiply': (0.9, 0.86, 0.76), 'saturation': 0.8},
    },
    # a jar and a burnt post
    once=[(810, 440, 1120, 680), (244, 300, 440, 560)],
    ends=[(0, 206), (710, 880)],
)

if __name__ == '__main__':
    write_cuts(VILLAGE)
