"""Where the ground of the Fig Ruin, the Dig and the Lion Terrace comes from: boxes and rows are in the paintings' own pixels (`sp_art.snapped`)."""
from sp_kits_inks import DIG_BARK, GREY_BARK, OLIVE, PALE_BARK, TEETH, WOOD
from sp_kits_ramps import FOOTING, GREY_STONE, LOAM, OCHRE_STONE, SILT, UMBER

INNER = {
    'fig': {
        'seed': 51,
        'top': {
            'picture': 'sp-ledge-fig',
            'leaves': True,
            'runs': [(24, 34, 368), (108, 34, 368)],
            'ends': {'l': (24, 17), 'r': (24, 386)},
            'foot': (8, 13),
            'ragged': 2.5,
            'crumbs': {'crumbs': 6, 'dents': 3, 'wide': 6, 'tall': 3},
            'grade': {'saturation': 0.74, 'brightness': 0.86, 'tint': (1.0, 0.98, 0.88)},
        },
        'size': (208, 480),
        'wall': {
            'picture': 'sp-fill-fig',
            'boxes': [(8, 104, 0, 312)],
            'even': True,
            'grade': {'saturation': 0.6, 'brightness': 0.84, 'tint': (0.98, 1.0, 0.9)},
            'quilt': {'patch': (40, 60), 'overlap': 12},
            'vary': {'calm': 0.32, 'own': 0.12, 'faded': (0.1, (40, 50, 50), (128, 122, 100))},
            'fallen': 0.4,
            'roots': {'many': (9, 50, 140, 5.2), 'bark': GREY_BARK},
        },
        'fringe': {
            **{'teeth': [(9, 22, 40, 26), (18, 10, 22, 14)], 'least': 7},
            'behind': {
                'picture': 'sp-ledge-fig',
                'runs': [(37, 36, 368), (121, 36, 368)],
                'grade': {'saturation': 0.7, 'brightness': 0.8},
            },
            **{'hangers': 30, 'roots': (9, 16, 38), 'bark': GREY_BARK, 'thick': 3.4},
            **{'creepers': (4, 14, 30), 'stem': (80, 90, 60), 'leaves': OLIVE},
        },
    },
    'dig': {
        'seed': 61,
        'top': {
            'picture': 'sp-ledge-forest',
            'runs': [(29, 52, 268), (93, 52, 268)],
            'ends': {'l': (9, 7), 'r': (9, 313)},
            'foot': (3, 8),
            'ragged': 2,
            'blades': 1,
            'crumbs': {'crumbs': 9, 'dents': 3, 'wide': 6, 'tall': 3},
            'grade': {'saturation': 0.66, 'brightness': 0.72, 'tint': (1.04, 0.97, 0.88)},
        },
        'size': (256, 512),
        'wall': {
            'earth': {
                'soil': {
                    # lumps of earth, each lit on its upper left, dark gaps between: a solid mass, not a far wall
                    'beds': (8, 30), 'wander': 5, 'blocks': (5, 17), 'warp': 4.5, 'stretch': 0.7, 'round': 2.5,
                    'light': 3.0, 'joint': 2.4, 'body': 4.3, 'grain': 0.45, 'cracks': 0.18, 'pits': 0.012,
                    'sunk': 0.3, 'fall': 0.9, 'beds_vary': 0.45, 'blocks_vary': 0.9,
                    'ramps': [UMBER, SILT, LOAM], 'shares': [0.55, 0.1, 0.35],
                },
                'pebbles': 1.5, 'stones': [GREY_STONE, OCHRE_STONE],
                'bricks': {'ramp': FOOTING, 'size': (6, 14), 'body': 4.2, 'runs': [(30, 150), (112, 110), (190, 190)]},
            },
            'vary': {'calm': 0.18, 'own': 0.04, 'patch': 90},
            'roots': {'many': (7, 40, 120, 1.6), 'bark': PALE_BARK},
        },
        'fringe': {
            **TEETH, 'rock': True, 'hangers': 34, 'roots': (16, 14, 40), 'bark': DIG_BARK, 'thick': 3.0,
            'timbers': (6, 4), 'wood': WOOD,
        },
    },
    'terrace': {
        'seed': 71,
        'top': {
            'picture': 'sp-tile-terrace-blocks-b',
            'runs': [(109, 6, 230)],
            'ends': {'l': (109, 3), 'r': (109, 236)},
            'foot': (6, 10),
            'ragged': 1.2,
            'crumbs': {'crumbs': 3, 'dents': 5, 'wide': 4, 'tall': 1},
            'grade': {'saturation': 0.8, 'brightness': 0.92},
        },
        'face': {
            'picture': 'sp-fill-terrace',
            'rows': (0, 104),
            'bleached': 0.85,
            'length': 272,
            'at': (194, 55),
            'grade': {'saturation': 0.62, 'brightness': 1.04, 'shade': (34, 50, 60)},
            'vary': {'calm': 0.24, 'own': 0.09, 'faded': (0.1, (70, 66, 62), (206, 192, 160))},
        },
        'wall': {
            'picture': 'sp-fill-terrace',
            'boxes': [(0, 18, 0, 285), (104, 122, 0, 285)],
            'bleached': 0.85,
            'grade': {'saturation': 0.6, 'brightness': 1.0, 'shade': (34, 50, 60)},
            'quilt': {'patch': (18, 64), 'overlap': 7, 'choices': 3},
            'vary': {'calm': 0.3, 'own': 0.12, 'faded': (0.3, (64, 62, 60), (200, 184, 150))},
        },
        'fringe': {**TEETH, 'hangers': 10, 'creepers': (6, 10, 24), 'stem': (110, 106, 74), 'leaves': OLIVE},
    },
}
