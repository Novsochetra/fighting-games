"""The Lychee Trail's ground for the tile maker: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_trail_ground.py`"""
from pk_ground_cut import Ground, write_cuts

TRAIL = Ground(
    'trail',
    straw=(840, 140, 1536, 272), flat=(41, 21, 11), rows=(246, 690), under=(112, 430),
    # painted orange, like the ground of the old mission: most of its colour goes
    deep={'multiply': (0.58, 0.575, 0.54), 'saturation': 0.42},
    tones={
        'block': {'multiply': (0.9, 0.87, 0.81), 'saturation': 0.6},
        'top': {'multiply': (0.92, 0.89, 0.83), 'saturation': 0.72},
        'earth': {'multiply': (0.62, 0.615, 0.58), 'saturation': 0.42},
        'under': {'multiply': (0.5, 0.49, 0.46), 'saturation': 0.46},
    },
    # the jar, the carved corner and the round stone
    once=[(222, 632, 540, 822), (1014, 326, 1336, 574), (794, 510, 956, 606)],
    slab=(132, 228), stones=0.67, finer=0.67, taller=1.3, shorter=0.7,
    window=(912, 400, 1440, 880), ring=(1036, 488, 1318, 745),
    sill=(1015, 726), sill_from=(182, 140, 507, 216),
)

if __name__ == '__main__':
    write_cuts(TRAIL)
