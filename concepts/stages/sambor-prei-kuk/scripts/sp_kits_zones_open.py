"""Where the ground of the open zones comes from: boxes and rows are in the paintings' own pixels (`sp_art.snapped`)."""
from sp_kits_inks import DRY, OLIVE, PALE_BARK, RUST_BARK, TEETH
from sp_kits_ramps import ORANGE, RED, SAND

RAVINE_ROCK = {
    'rock': {
        'beds': (6, 34), 'blocks': (12, 56), 'stretch': 0.55, 'body': 5.8, 'cracks': 0.4, 'light': 8,
        'warp': 3, 'round': 4, 'wander': 14, 'laminae': 0.25, 'lamina': 1.0, 'grain': 0.35, 'split': 18,
        'fall': 1.6, 'joint': 1.2, 'sunk': 0.45, 'fissures': 9,
        'ramps': [ORANGE, SAND, RED], 'shares': [0.6, 0.15, 0.25],
    },
    'vary': {'calm': 0.2, 'own': 0.05, 'patch': 90},
}

OPEN = {
    'forest': {
        'seed': 21,
        'top': {
            'picture': 'sp-ledge-forest',
            'runs': [(29, 52, 268), (93, 52, 268)],
            'ends': {'l': (9, 7), 'r': (9, 313)},
            'foot': (3, 8),
            'ragged': 2,
            'grade': {'saturation': 0.95, 'brightness': 0.92},
        },
        'wall': {
            'picture': 'sp-fill-forest',
            'boxes': [(12, 112, 0, 261)],
            'grade': {'saturation': 0.82, 'brightness': 0.94},
            'vary': {'calm': 0.44, 'own': 0.12, 'faded': (0.55, (62, 36, 34), (186, 104, 60))},
        },
        'fringe': {**TEETH, 'hangers': 20, 'roots': (7, 14, 32), 'bark': PALE_BARK, 'creepers': (3, 14, 26), 'stem': (92, 84, 54), 'leaves': DRY},
    },
    'moat': {
        'seed': 31,
        'top': {
            'picture': 'sp-ledge-moat',
            'runs': [(15, 52, 300), (89, 28, 268)],
            'ends': {'l': (89, 14), 'r': (15, 313)},
            'foot': (6, 12),
            'ragged': 2.5,
            'crumbs': {'crumbs': 5, 'dents': 4, 'wide': 5, 'tall': 2},
            'grade': {'saturation': 0.9, 'brightness': 0.95},
        },
        'wall': {
            'picture': 'sp-fill-moat',
            'grade': {'saturation': 0.76, 'brightness': 1.0},
            'quilt': {'patch': (56, 72), 'overlap': 22, 'choices': 2},
            'vary': {'calm': 0.36, 'faded': (0.3, (56, 30, 34), (172, 78, 60))},
        },
        'fringe': {**TEETH, 'hangers': 18, 'roots': (4, 12, 28), 'bark': RUST_BARK, 'creepers': (6, 14, 30), 'stem': (80, 86, 56), 'leaves': OLIVE},
    },
    'ravine': {
        'seed': 41,
        'size': (256, 512),
        'top': {
            'picture': 'sp-ledge-ravine',
            'runs': [(14, 20, 276), (80, 26, 288)],
            'ends': {'l': (14, 11), 'r': (80, 294)},
            'foot': (4, 11),
            'ragged': 2,
            'grade': {'saturation': 0.84, 'brightness': 0.94},
        },
        'wall': RAVINE_ROCK,
        'fringe': {**TEETH, 'rock': True, 'hangers': 9, 'roots': (6, 12, 26), 'bark': RUST_BARK},
    },
    'ravine-bed': {
        'seed': 47,
        'top': {
            'picture': 'sp-tile-ravine-blocks',
            'runs': [(97, 8, 222)],
            'ends': {'l': (97, 5), 'r': (97, 223)},
            'foot': (6, 13),
            'ragged': 2,
            # dry ochre mud, not a pale crust
            'grade': {'saturation': 0.9, 'brightness': 0.72, 'tint': (1.0, 0.9, 0.7)},
        },
        'wall': {
            **RAVINE_ROCK,
            'rock': {
                **RAVINE_ROCK['rock'], 'beds': (12, 30), 'blocks': (18, 52), 'stretch': 0.22, 'round': 5,
                'shares': [0.35, 0.5, 0.15], 'sunk': 0.2, 'body': 5.2,
            },
        },
        'size': (256, 512),
        'fringe': {**TEETH, 'rock': True, 'hangers': 6, 'roots': (5, 10, 22), 'bark': RUST_BARK},
    },
}
