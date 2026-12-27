"""Where each stone of `gal-roofs-2` is: the box from joint to joint, by name; and where the tilted ones of the heap in `gal-scene` are,
which lie before water as light as they are, by their outlines."""

SHEET = 'gal-roofs-2'
# the boxes of the stones of the sheet: slabs of the two roofs, of the two torn parts, the stair's, the heap's, the kerbs'
STONES = {
    'chipped': (35, 16, 63, 29), 'ember': (63, 16, 92, 29), 'long': (92, 16, 123, 29), 'patch': (124, 16, 149, 29),
    'plain': (150, 16, 176, 29), 'corner': (176, 16, 198, 29), 'square': (235, 16, 258, 29), 'holed': (258, 16, 288, 29),
    'even': (288, 16, 314, 29), 'cracked': (315, 16, 337, 29), 'end': (338, 16, 350, 29),
    'great': (73, 64, 118, 80), 'red': (119, 64, 158, 80), 'broad': (228, 64, 268, 80), 'wide': (268, 64, 311, 80),
    'stair': (243, 134, 296, 149), 'stair-left': (242, 159, 267, 180), 'stair-right': (267, 149, 294, 173),
    'stair-small': (254, 150, 272, 159),
    'top-left': (98, 124, 130, 143), 'top-mid': (130, 124, 152, 134), 'top-right': (152, 124, 165, 134),
    'heap-great': (102, 141, 138, 164), 'heap-red': (139, 134, 165, 153), 'heap-wine': (132, 153, 169, 175),
    'heap-side': (92, 143, 101, 158), 'heap-low': (73, 159, 90, 168), 'heap-knob': (90, 159, 104, 172),
    'heap-foot': (67, 168, 86, 181), 'heap-worn': (94, 167, 113, 181), 'heap-ember': (113, 164, 138, 182),
    'heap-end': (158, 174, 173, 182),
    'kerb-a': (20, 198, 42, 208), 'kerb-b': (42, 198, 75, 208), 'kerb-c': (75, 198, 91, 208), 'kerb-d': (91, 198, 110, 208),
    'kerb-e': (110, 198, 141, 208), 'kerb-f': (141, 198, 160, 208), 'kerb-g': (160, 198, 187, 208), 'kerb-h': (187, 198, 198, 208),
    'kerb-i': (218, 198, 242, 208), 'kerb-j': (242, 198, 262, 208), 'kerb-k': (262, 198, 302, 208), 'kerb-l': (302, 198, 335, 208),
    'kerb-m': (335, 198, 365, 208),
    # what hangs under the torn parts
    'hung-a': (86, 80, 103, 88), 'hung-b': (104, 80, 125, 93), 'hung-c': (86, 88, 104, 101), 'hung-d': (99, 93, 118, 105),
    'hung-e': (250, 82, 262, 95), 'hung-f': (262, 80, 281, 104), 'hung-g': (285, 80, 301, 90), 'hung-h': (280, 89, 293, 98),
}

# the fallen stones that lean on each other in the scene, from a row on: (row, first column, past the last), and the row past them
LEANING = {
    'lean-brown': ((158, 54, 61), (159, 52, 67), (160, 51, 68), (161, 51, 69), (165, 52, 69), (166, 60, 68), (168, 63, 68), 169),
    'lean-sand': ((169, 48, 59), (172, 45, 59), (175, 45, 58), (176, 43, 57), (180, 42, 56), (183, 44, 55), 184),
    'lean-rust': ((169, 71, 79), (170, 67, 80), (171, 63, 80), (172, 60, 80), (177, 60, 77), (178, 61, 75), (179, 61, 73),
                  (180, 61, 65), 181),
    'lean-wine': ((162, 80, 89), (163, 80, 90), (164, 78, 90), (167, 80, 90), (172, 81, 90), 174),
}
