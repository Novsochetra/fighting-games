"""The numbers of what the raiders built on the Outer Wall's painted screen: the scaffold and the hoist of the scene, in the
game's heights, and the stone on its rope."""

# a pole is one straight piece from top to foot: the painted shaft goes on up and down, and its lashings are laid over it
POLES = {
    'front': {'top': (124, 91, 128, 106), 'shaft': (124, 113, 128, 135)},
    'behind': {'top': (128, 90, 131, 106), 'shaft': (128, 114, 130, 134)},
}
LASHED = {'high': (123, 107, 129, 113), 'low': (123, 150, 129, 156), 'mid': (57, 126, 63, 131), 'foot': (57, 171, 63, 175)}
# (which, first column, first row, foot, rows with a lashing), the hindmost first
LOOKOUT_POLES = [
    ('behind', 112, 81, 144, ()),
    ('front', 108, 82, 192, (('high', 97), ('low', 145))),
    ('front', 67, 80, 192, (('high', 97), ('mid', 116), ('low', 145), ('foot', 166))),
]
SCAFFOLD_POLES = [
    ('behind', 137, 134, 155, ()),
    ('front', 133, 135, 192, (('low', 145),)),
]
# the slanting leg behind a pair of poles, and the foot of it: box, first column, first row, foot, mirrored
LEG = (128, 157, 135, 194)
LEGS = {'scaffold': (137, 152, 192, False), 'lookout': (62, 147, 192, True)}
# both decks are the painting's own from end to end; the high one ends sooner here, the low one goes in behind the lintel
BOARDS = {'high': ((62, 106, 108, 113), (71, 96)), 'low': ((62, 149, 124, 155), (71, 144))}
ENDS = {'high': ((128, 106, 134, 113), (112, 96)), 'low': ((128, 149, 133, 155), (137, 144))}
BRACES = {'high': ((62, 113, 80, 130), (71, 103)), 'low': ((62, 155, 80, 175), (71, 150))}

# where each part of the hoist goes, and how long it is where it is not as long as painted
HOIST = {'leg': (225, 47, 65), 'beam': (229, 39), 'post': (294, 39, 81), 'brace': (276, 47), 'back': (301, 98)}
GUY = [(274, 0, 24), (275, 24, 48), (276, 48, 70)]
# the post is this wide but at its two lashings: columns of its box, rows of it
POST, POST_LASHED = (1, 8), ((29, 35), (59, 64))
# the stone it holds is 24 by 24: its foot on row 92 as it hangs, on row 168 once it has fallen
HANGS, FALLS, RING, SLING, ROPE = (246, 68), (246, 144), (253, 39), (248, 54), (256, 55)

# what each picture is made of, first drawn first, and how many colours it keeps
PICTURES = {
    'painted-great': (('great_wall',), 96),
    'painted-hoist': (('hoist',), 40),
    'painted-stump': (('stump',), 56),
    'painted-rampart': (('rampart',), 160),
    'painted-heap': (('heap',), 72),
    'painted-breach': (('breach',), 72),
    'painted-stair': (('stair',), 80),
    'painted-ground': (('ground',), 72),
    'painted-scaffold': (('scaffold',), 40),
    'painted-lookout': (('lookout',), 40),
    'painted-block': (('fallen',), 48),
}
# a deck's picture is laid by the middle of its span
MIDDLES = {'painted-scaffold': 106, 'painted-lookout': 90}
# drawn from the middle of the block, the top of the frame on the row its ceiling is on: (columns, rows)
LOAD_FRAME = (244, 34, 272, 92)
# the tip of the lamp's flame leans a pixel to and fro
FLICKERS = {'painted-lamp-0': 0, 'painted-lamp-1': 1, 'painted-lamp-2': -1}
# the rows under the hoist's ring, which go a pixel to and fro
SWINGS = {'painted-load-0': 0, 'painted-load-1': 1, 'painted-load-2': -1}
UNDER_THE_RING = 56
# rises of the zone's ground from end to end, by the offset each begins at (23-preah-khan-wall-ground.js)
RISES = [(-132, 80), (-100, 64), (-68, 72), (-52, 64), (-36, 56), (-20, 48), (-4, 40), (44, 32), (60, 24), (76, 0), (108, -8),
         (300, 0), (316, 8), (332, 16), (348, 24), (364, -8), (540, 0), (556, 8), (572, 16), (604, 8), (620, 0), (636, -8),
         (748, -16), (780, -8), (796, 16), (828, 40), (860, 80), (876, 64), (892, 72), (1068, 80), (1152, 216)]
# what the ground kit fills in the middle, as each end has a list of its own: (first offset, past the last, row of its top,
# row under its foot)
MASSES = [(300, 316, 184, 192), (316, 332, 176, 192), (332, 348, 168, 192), (348, 364, 160, 192), (288, 748, 192, 232),
          (540, 556, 184, 192), (556, 572, 176, 192), (572, 604, 168, 192), (604, 620, 176, 192), (620, 636, 184, 192),
          (476, 508, 112, 152), (508, 572, 112, 136), (604, 620, 120, 136), (620, 636, 120, 144), (636, 652, 120, 152),
          (652, 716, 112, 136), (716, 748, 104, 144), (492, 540, 72, 80)]
IN_FRONT = ('painted-stump', 'painted-rampart', 'painted-heap', 'painted-breach', 'painted-stair', 'painted-ground')
