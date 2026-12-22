"""The colours of the flood in each zone, by the colour script of `direction.md`: one drawing
(pd_water_strips.py, pd_water_marks.py) in seven looks.

    ramp     its body, from the deepest silt to the wet edge at the back
    light    what the sky lays on it, dim to bright
    foam     broken water
    glint    [(colour, how often)] of the sparks that drift on it
    far      the scene's own painted water, which its back rows run into
    shore    (row, rows, bar): where its far water starts to come in, over how many rows, and how
             sparse it is there; SHORE where it says nothing
    steep    how fast it deepens toward the viewer
    threads  how many lines of current it shows; `lace`, how much of it is laced with foam (0 to 1),
             and `sheen`, how much of the sky lies on it in broad patches
    things   what is carried along: (colours light to dark, how long)
"""
STRAW = [(222, 190, 112), (184, 146, 76), (110, 82, 46)]
LEAF = [(134, 146, 84), (92, 106, 58), (52, 64, 42)]
DEAD = [(170, 106, 60), (126, 74, 44), (72, 46, 34)]
PETAL = [(246, 238, 214), (232, 204, 132), (150, 138, 104)]
CHIP = [(178, 98, 62), (128, 62, 42), (66, 34, 30)]
DUN = [(120, 116, 104), (82, 80, 76), (40, 42, 48)]
GILT = [(236, 180, 84), (186, 116, 56), (96, 62, 44)]

SHORE = (8, 10, 1.2)

LOOKS = {
    'fields': {
        'ramp': [(76, 73, 60), (98, 94, 78), (121, 116, 97), (142, 138, 117), (161, 157, 135), (177, 174, 153), (192, 191, 172)],
        'light': [(166, 168, 154), (190, 193, 180), (212, 216, 204), (232, 235, 225)],
        'foam': (233, 234, 221),
        'glint': [((236, 233, 208), 5), ((214, 198, 150), 2)],
        'far': (152, 160, 138), 'steep': 0.85, 'threads': 18, 'lace': 0, 'sheen': 0.75,
        'things': [(STRAW, 9), (LEAF, 4), (STRAW, 6), (STRAW, 11), (DEAD, 4)],
    },
    'canal': {
        'ramp': [(30, 35, 27), (41, 48, 37), (55, 64, 50), (71, 82, 67), (90, 103, 88), (112, 125, 111), (136, 149, 138)],
        'light': [(112, 127, 124), (137, 153, 152), (164, 179, 178), (193, 205, 202)],
        'foam': (222, 230, 224),
        'glint': [((208, 219, 214), 5), ((226, 178, 104), 1)],
        'far': (150, 160, 148), 'shore': (0, 14, 1.9), 'steep': 1.5, 'threads': 17, 'lace': 0, 'sheen': 0.3,
        'things': [(LEAF, 5), (STRAW, 7), (LEAF, 3), (DEAD, 4)],
    },
    'village': {
        'ramp': [(28, 34, 33), (38, 46, 43), (50, 60, 55), (64, 75, 69), (80, 92, 86), (98, 111, 105), (118, 132, 127)],
        'light': [(102, 118, 117), (127, 144, 145), (155, 172, 172), (186, 200, 198)],
        'foam': (220, 228, 223),
        'glint': [((196, 209, 206), 4), ((238, 178, 92), 3)],
        'far': (130, 143, 143), 'steep': 1.1, 'threads': 17, 'lace': 0, 'sheen': 0.1,
        'things': [(LEAF, 4), (STRAW, 6), (DEAD, 3), (LEAF, 5)],
    },
    'cut': {
        'ramp': [(40, 25, 25), (55, 33, 29), (72, 43, 35), (91, 56, 43), (111, 71, 54), (131, 90, 71), (152, 113, 93)],
        'light': [(140, 112, 98), (166, 143, 129), (194, 177, 164), (219, 208, 196)],
        'foam': (239, 231, 219),
        'glint': [((226, 214, 202), 4), ((244, 170, 92), 1)],
        'far': (112, 92, 86), 'steep': 1, 'threads': 16, 'lace': 0.3, 'sheen': 0,
        'things': [(CHIP, 3), (LEAF, 5), (DEAD, 7), (CHIP, 4), (LEAF, 3)],
    },
    'cave': {
        'ramp': [(16, 18, 21), (22, 25, 27), (30, 33, 33), (39, 43, 41), (50, 55, 53), (62, 68, 67), (76, 84, 84)],
        'light': [(60, 69, 74), (84, 96, 101), (120, 133, 138), (170, 183, 186)],
        'foam': (212, 222, 222),
        'glint': [((170, 200, 216), 4), ((108, 124, 132), 3)],
        'far': (47, 53, 62), 'steep': 0.8, 'threads': 13, 'lace': 0, 'sheen': 0,
        'things': [(DUN, 5), (DUN, 3), (DUN, 4)],
    },
    'terraces': {
        'ramp': [(50, 62, 52), (66, 80, 67), (84, 100, 84), (105, 122, 104), (128, 145, 125), (151, 167, 146), (172, 186, 166)],
        'light': [(166, 172, 136), (198, 198, 154), (226, 221, 182), (244, 240, 216)],
        'foam': (240, 242, 228),
        'glint': [((250, 238, 196), 5), ((255, 214, 122), 4)],
        'far': (166, 184, 165), 'steep': 1, 'threads': 17, 'lace': 0, 'sheen': 0.6,
        'things': [(PETAL, 3), (LEAF, 5), (PETAL, 2), (DEAD, 4), (PETAL, 3)],
    },
    'court': {
        'ramp': [(58, 42, 38), (82, 58, 44), (110, 78, 52), (140, 102, 62), (170, 128, 76), (198, 156, 94), (221, 184, 120)],
        'light': [(196, 154, 92), (221, 184, 116), (242, 212, 146), (253, 233, 182)],
        'foam': (255, 244, 214),
        'glint': [((255, 238, 180), 6), ((255, 214, 122), 3)],
        'far': (226, 194, 128), 'steep': 1, 'threads': 17, 'lace': 0, 'sheen': 0.4,
        'things': [(GILT, 4), (PETAL, 3), (GILT, 6), (LEAF, 4)],
    },
}
