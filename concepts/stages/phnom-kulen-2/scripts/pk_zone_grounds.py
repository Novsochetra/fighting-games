"""The grounds of zones 2 to 6 for the tile maker: `PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_zone_grounds.py river`"""
import sys

from pk_ground_cut import Ground, write_cuts

GROUNDS = [
    Ground(
        'river',
        straw=(850, 0, 1536, 190), flat=(49, 29, 15), rows=(313, 724), under=(47, 435),
        # wet tan, not orange
        deep={'multiply': (0.66, 0.66, 0.68), 'saturation': 0.7},
        tones={
            'block': {'multiply': (0.98, 0.99, 1), 'saturation': 0.66},
            'top': {'multiply': (0.99, 1, 1.02), 'saturation': 0.66},
            'earth': {'multiply': (0.7, 0.7, 0.72), 'saturation': 0.7},
            'under': {'multiply': (0.6, 0.62, 0.63), 'saturation': 0.5},
        },
        slab=(104, 204), stones=0.6, finer=0.6, taller=1.2, shorter=0.72, matte=196,
        window=(878, 204, 1508, 832), ring=(987, 304, 1397, 769),
    ),
    Ground(
        'cave',
        straw=(880, 0, 1536, 200), flat=(34, 18, 8), rows=(338, 695), under=(0, 405),
        # slate, in the blue light that comes through the water
        deep={'multiply': (0.86, 1, 1.24), 'saturation': 0.6},
        tones={
            'block': {'multiply': (1.0, 1.08, 1.22), 'saturation': 0.62},
            'top': {'multiply': (1.04, 1.12, 1.26), 'saturation': 0.62},
            'earth': {'multiply': (0.9, 1.04, 1.28), 'saturation': 0.6},
            'under': {'multiply': (0.66, 0.75, 0.87), 'saturation': 0.55},
        },
        slab=(78, 156), stones=0.6, finer=0.6, taller=1.5, shorter=0.68, matte=150, ends=[(20, 130), (762, 876)], down=14,
        window=(911, 224, 1508, 820), ring=(974, 317, 1445, 702), plain=((112, 202, 786, 366),),
    ),
    Ground(
        'falls',
        straw=(890, 0, 1536, 220), flat=(50, 26, 7), rows=(302, 752), under=(0, 490),
        # sand and ochre, never the glowing orange of the old mission
        deep={'multiply': (0.6, 0.61, 0.62), 'saturation': 0.52},
        tones={
            'block': {'multiply': (0.94, 0.95, 0.95), 'saturation': 0.66},
            'top': {'multiply': (1.0, 1.01, 1.0), 'saturation': 0.72},
            'earth': {'multiply': (0.62, 0.63, 0.64), 'saturation': 0.52},
            'under': {'multiply': (0.66, 0.68, 0.68), 'saturation': 0.55},
        },
        slab=(60, 128), stones=0.6, finer=0.6, taller=1.45, shorter=0.5, matte=192, ends=[(18, 164), (760, 890)], down=15, plain=((92, 150, 812, 318),),
        window=(920, 232, 1511, 819), ring=(1020, 325, 1410, 765),
    ),
    Ground(
        'elephant',
        straw=(880, 0, 1536, 200), flat=(45, 23, 10), rows=(268, 714), under=(20, 416),
        deep={'multiply': (0.78, 0.76, 0.74), 'saturation': 0.6},
        tones={
            'block': {'multiply': (1.12, 1.08, 1.04), 'saturation': 0.68},
            'top': {'multiply': (1.06, 1.05, 1.02), 'saturation': 0.66},
            'earth': {'multiply': (0.8, 0.78, 0.76), 'saturation': 0.6},
            'under': {'multiply': (0.72, 0.72, 0.72), 'saturation': 0.58},
        },
        slab=(76, 192), stones=0.6, finer=0.6, taller=1.1, shorter=0.76, matte=188,
        window=(915, 228, 1510, 820), ring=(1000, 298, 1422, 762),
    ),
    Ground(
        'crown',
        straw=(880, 0, 1536, 200), flat=(36, 20, 13), rows=(280, 724), under=(60, 462),
        # broken stone over an old ship, in the blue of the dusk
        deep={'multiply': (0.82, 0.88, 0.96), 'saturation': 0.5},
        tones={
            'block': {'multiply': (1.14, 1.16, 1.24), 'saturation': 0.6},
            'top': {'multiply': (1.2, 1.2, 1.28), 'saturation': 0.62},
            'earth': {'multiply': (0.86, 0.92, 1.0), 'saturation': 0.5},
            'under': {'multiply': (0.88, 0.92, 1.0), 'saturation': 0.55},
        },
        slab=(92, 216), stones=0.6, finer=0.6, taller=1.05, shorter=0.74, matte=170, ends=[(38, 118)], down=12,
        window=(934, 231, 1489, 787), ring=(940, 283, 1484, 782),
    ),
]

if __name__ == '__main__':
    for ground in GROUNDS:
        if ground.name in sys.argv[1:]:
            write_cuts(ground)
