"""The Drowned Forest's ground for the tile maker: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_forest_ground.py`"""
from ts_ground_cut import Ground, write_cuts

FOREST = Ground(
    'forest',
    straw=(880, 120, 1536, 250), flat=(23, 41, 39), rows=(353, 637), under=(696, 900),
    deep={'multiply': (0.66, 0.76, 0.74), 'saturation': 0.7},
    tones={
        'block': {'multiply': (1.02, 0.96, 0.9), 'saturation': 0.95, 'lift': 4},
        # the moon lies on the tops: the path is the palest thing of the ground
        'top': {'multiply': (1.14, 1.04, 0.94), 'saturation': 0.95, 'lift': 6},
        'earth': {'multiply': (0.84, 0.92, 0.88), 'saturation': 0.72},
        'under': {'multiply': (0.9, 0.94, 0.9), 'saturation': 0.78},
    },
    # a broken jar and the knot of a great root
    once=[(1020, 580, 1312, 800), (890, 100, 1060, 250)],
    ends=[(0, 172), (745, 880)], slab=(66, 176), down=15,
    sides_from=176, sides=(0.6, 0.66, 0.66),
)

if __name__ == '__main__':
    write_cuts(FOREST)
