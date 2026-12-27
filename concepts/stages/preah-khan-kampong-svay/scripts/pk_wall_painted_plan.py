"""Where each thing of the Outer Wall's painted screen lies: columns are those of the screen with the camera at 3918, and
the picture may reach past both its sides."""

# (first column, walk row, copings of `pk_wall_painted_pieces.py` with their colour, the corners that stand free), a joint
# between two of them. Both open ends reach a little past the walk, as their corners are round
LEFT, RIGHT = ('TL', 'BL'), ('TR', 'BR')
STUMP_WALK = (159, 72, (('g', 'grey'), ('cap', 'sand')), ('TL', 'TR'))
WALKS = [
    (139, 112, (('f', 'sand'), ('p', 'grey'), ('c', 'sand')), LEFT + RIGHT),
    (271, 120, (('o', 'sand'), ('y', 'sand')), LEFT),
    (319, 112, (('k', 'sand'), ('p', 'grey')), LEFT),
    (383, 104, (('-b', 'sand'),), ('TR', 'TL')),
]
# the walks of the breach, going up to the right: each open end reaches past its walk
BREACH_WALKS = [
    (419, 200, (('o', 'sand'),), ('TL',)), (449, 192, (('y', 'sand'),), ('TL',)), (464, 168, (('e', 'sand'),), LEFT),
    (496, 144, (('l', 'grey'),), LEFT),
]
# where the breach ends and the gate's old face begins, and the last row a shaken camera shows
GATE_FROM, BREACH_FOOT = 530, 226
# the door under the roof's left end: first column, first row, how high. What stands to its left goes in behind it
DOOR, BEHIND_THE_DOOR = (146, 138, 54), 152
# the tunnel's far wall ends behind the pier on its right
PIER_HIDES = 410
# a prop stands under a joint of the roof, with a short beam on its head: the middle of the pole, the beam's row
PROPS = [(215, 139), (370, 138)]
# one oil lamp under the roof, far from the beam: its column and row, and where its flame is
LAMP, FLAME_AT = (319, 137), (330, 163)

# the heap under the hole, on the game's rows: 184 over 210 to 226, 176 to 242, 168 to 274 where the stone falls, then 176
# to 290 and 184 to 306. Whole stones of `wall-face-2`, blocks and stones of the painted heap: (stone or thing, colour,
# mirrored, column, row), the hindmost first. On top a coping of the roof has come down flat: over its light edge the shade
# of the stone that falls there is seen at once
LANDING = (241, 168, (('o', 'sand'),), ('TR', 'BR'))
PILE = [
    (68, None, False, 288, 184), (37, None, False, 206, 184), ('low', 'rust', False, 269, 176), (15, None, False, 243, 181),
    ('pale', 'sand', False, 219, 176), ('slant', 'rust', False, 253, 180),
]

# plain rows that are left out of a stone, so that its own dark foot stands on the floor
LOW_ENOUGH = {'pale': slice(11, 16)}

# the stair of fallen stones at the great wall's foot: 160 over 18 to 34, then 168, 176 and 184 going left. Between and under
# them the great wall's own face goes on: this box of the screen
WALL_UNDER = (-30, 160, 34, 192)
STAIR = [
    ('y', 'sand', 17, 160, ('TL', 'TR', 'BR')), ('w', 'grey', 1, 168, ('TL',)), ('u', 'sand', -17, 176, ('TL',)),
    ('v', 'grey', -31, 184, ('TL',)),
]
# what each of them lies on, down into the earth: (stone of `wall-face-2`, column, row)
STAIR_STANDS_ON = [(27, 18, 172), (52, 1, 181), (46, -14, 189)]

# the floor: the earth of `wall-scene-d` with its light edge on the walk row, the light the beam has left on it under the
# beam, and turned over past both its sides. Boxes of the painting, the first column and row, mirrored
GROUND = [
    ((0, 194, 384, 216), -24, 192, False), ((0, 194, 18, 216), -42, 192, True), ((326, 194, 384, 216), 360, 192, True),
]
# stones of the old road stand in the earth, no two as deep nor as far apart: (stone, column, row); and the yard's last kerb
ROAD = [
    (69, -76, 207), (25, -39, 207), (45, -57, 226), (71, 396, 194),
    (38, 21, 203), (43, 47, 206), (47, 104, 198), (28, 133, 204), (15, 196, 209), (71, 236, 202), (26, 291, 205),
    (1, 340, 200), (21, 360, 210),
]
EARTH_FROM = 198
KERB = [(-109, 192, (('f', 'sand'), ('g', 'grey')), ())]
# grass and ferns: (name, mirrored, column of its left, row of its foot)
GREEN = {
    'great': [('tuft', True, 24, 82)],
    'rampart': [('grass', True, 214, 113)],
    'tunnel': [('tuft', False, 190, 193), ('frond', False, 351, 193), ('tuft', True, 298, 193)],
    'ground': [('fern', False, 28, 193), ('tuft', False, 125, 193)],
}
# moss in the joints: (name, mirrored, column, row)
MOSS = {
    'great': [('long', False, 25, 103), ('short', False, -1, 120), ('wide', True, 20, 149)],
    'rampart': [('short', True, 208, 125), ('low', False, 335, 124)],
}
