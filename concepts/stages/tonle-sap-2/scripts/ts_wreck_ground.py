"""The Wreck's ground for the tile maker: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_wreck_ground.py`"""
from ts_ground_cut import Ground, write_cuts

WRECK = Ground(
    'wreck',
    straw=(835, 140, 1536, 245), flat=(37, 47, 43), rows=(395, 738), under=(627, 924), shorter=0.5,
    deep={'multiply': (0.4, 0.48, 0.48), 'saturation': 0.6},
    tones={
        # chalk grey, not the warm bone it was painted in
        'block': {'multiply': (0.8, 0.88, 0.88), 'saturation': 0.66},
        'top': {'multiply': (0.82, 0.9, 0.89), 'saturation': 0.66},
        # the cells and plates in the wall were painted as bright as the path
        'earth': {'multiply': (0.47, 0.56, 0.56), 'saturation': 0.62},
        'under': {'multiply': (0.54, 0.62, 0.62), 'saturation': 0.6},
    },
    sides_from=230, sides=(0.6, 0.68, 0.68),
)

if __name__ == '__main__':
    write_cuts(WRECK)
