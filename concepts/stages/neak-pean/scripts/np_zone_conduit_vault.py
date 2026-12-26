"""The Conduit's broken vault: chatgpt/broken-roof cut along its own stones and hung over the steps the
roof has on the road, so that each tooth of it is a tooth of the painting. No stretch comes twice on one
screen. What still shows between two pieces is the drain's plain laterite, in the dark.
"""
import numpy as np

from np_zone_conduit_cells import art
from np_zone_conduit_floor import COURSES, WIDE, laid, stone_of_wall
from np_zone_conduit_ground import FROM, TALL, TO
from np_zone_conduit_lip import LIP_AT, lip

ROOF_WIDE = 543
PLUM_BELOW = 95
# where the sandstone lintel is cracked through: (row, column); what lies right or left of it is a half
CRACK = [(68, 338), (72, 332), (78, 325), (84, 321), (90, 316)]
# the painting's boxes, (left, top, right, foot), in which a piece's own stones lie; `halved` takes the
# lintel only on one side of its crack; then how far the piece is pushed along and down
PIECES = {
    'landing': ([(395, 30, 446, 88)], None, (-425, -52)),
    'vault-left': ([(446, 30, 543, 113)], None, (-352, -53)),
    'vault-middle': ([(0, 30, 90, 87), (0, 87, 39, 98)], None, (191, -53)),
    'vault-right': ([(345, 30, 446, 121), (316, 69, 345, 90), (343, 89, 359, 136)], 'right', (-101, -63)),
    'sump-side': ([(104, 30, 172, 84), (131, 84, 164, 98), (122, 98, 151, 113), (124, 84, 137, 153)], None, (296, -52)),
    'squeeze-foot': ([(488, 88, 534, 109)], None, (13, -13)),
    'squeeze-side': ([(395, 72, 446, 121), (376, 89, 395, 121)], None, (121, -46)),
    # the row above that foot ends in the foot's own last brick
    'squeeze-end': ([(527, 99, 534, 109)], None, (13, -24)),
    'squeeze': ([(230, 42, 338, 160), (207, 94, 230, 113), (197, 79, 230, 90), (192, 88, 230, 97)], 'left', (222, -37)),
    'hall-side': ([(376, 30, 446, 88)], None, (167, -52)),
    'curtain-far': ([(330, 30, 376, 89), (316, 69, 345, 90)], 'right', (531, -69)),
    'curtain': ([(172, 30, 338, 160)], 'left', (531, -69)),
    'cistern-left': ([(480, 30, 543, 98), (473, 73, 480, 98), (480, 98, 534, 113)], None, (396, -69)),
    'cistern-right': ([(362, 30, 446, 121)], None, (567, -71)),
    'cistern-band': ([(23, 58, 88, 75)], None, (904, -57)),
}
# the lintel is told once, cracked, over the squeeze: these pieces get plain courses in its place, the
# painting's own beside it, which run on from its last column to its first
REFACED = ('vault-right', 'curtain', 'curtain-far')
SLAB = (252, 69, 396, 91)
COURSE_FIRST, COURSE_WIDE = 474, 122
# the roof's steps on the road, as np_zone_conduit_ground reads them, less this many rows for the base
INSIDE = 14
# a run of stones is never this narrow
ROOT_WIDE = 6


def untinted(pixels):
    """The painting's shade is plum; the drain's is jade."""
    out = pixels.astype(float)
    red, green, blue = out[..., 0], out[..., 1], out[..., 2]
    grey = red * 0.3 + green * 0.59 + blue * 0.11
    share = np.clip((blue - green) / 14, 0, 1) * np.clip((PLUM_BELOW - grey) / 40, 0, 1)
    for channel, much in enumerate((0.95, 1.02, 1.0)):
        out[..., channel] += (grey * much - out[..., channel]) * share

    return out.round().astype(np.uint8)


def paled(pixels):
    """What hangs free under the stones is root, brick red on the painting; here it is pale brown."""
    solid = pixels[..., 3] > 0
    thin = solid.copy()
    for reach in range(ROOT_WIDE + 1):
        thin &= ~np.all([np.roll(solid, by, 1) for by in range(-reach, ROOT_WIDE + 1 - reach)], axis=0)

    out = pixels.astype(float)
    grey = out[..., :3] @ (0.3, 0.59, 0.11)
    out[thin, :3] += (grey[thin, None] * (1.12, 1.0, 0.8) - out[thin, :3]) * 0.75

    return out.clip(0, 255).round().astype(np.uint8)


def halved(mask, side):
    rows, columns = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
    crack = np.interp(rows, [row for row, _ in CRACK], [column for _, column in CRACK])
    lintel = (rows >= CRACK[0][0]) & (rows < CRACK[-1][0])
    mask &= ~lintel | (columns >= crack if side == 'right' else columns <= crack + 1)


def refaced(roof):
    """The roof with plain courses where its lintel lay, under the moss that hangs over it."""
    left, top, right, foot = SLAB
    out = roof.copy()
    columns = (COURSE_FIRST + np.arange(right - left) % COURSE_WIDE) % ROOF_WIDE
    spot = out[top:foot, left:right]
    moss = spot[..., 1].astype(int) > spot[..., 0].astype(int) - 6
    out[top:foot, left:right] = np.where(moss[..., None], spot, roof[top:foot, columns])
    # the borrowed courses have a gap where their own roof steps up
    for row in range(top, foot):
        gap = out[row, left:right, 3] == 0
        out[row, left:right][gap] = out[row - 1, left:right][gap]

    return out


def piece(name):
    """(the piece, its offset, its row) as it hangs on the road."""
    boxes, side, (along, down) = PIECES[name]
    roof = art('broken-roof', ROOF_WIDE)
    if name in REFACED:
        roof = refaced(roof)

    mask = np.zeros(roof.shape[:2], bool)
    for left, top, right, foot in boxes:
        mask[top:foot, left:right] = True

    if side:
        halved(mask, side)

    return paled(untinted(np.where(mask[..., None], roof, 0).astype(np.uint8))), along, down


def base(roof):
    """The wall over the vault, course by course, only well inside the roof's own steps."""
    canvas = np.zeros((TALL, TO - FROM, 4), np.uint8)
    top = -18
    for course in range(len(COURSES)):
        for joint in COURSES[course][2]:
            for turn in range(-2, 5):
                laid(canvas, stone_of_wall(course, joint), joint + 77 + turn * WIDE, top)

        top += COURSES[course][1] - COURSES[course][0]

    kept = roof.copy()
    kept[:-INSIDE] &= roof[INSIDE:]
    kept[:, INSIDE:] &= roof[:, :-INSIDE]
    kept[:, :-INSIDE] &= roof[:, INSIDE:]
    canvas[~kept] = 0

    return canvas


def vault(canvas, over=0):
    """`over`: how many rows of the canvas lie over the screen's top. The lip the curtain comes over is
    let into the joint under the vault's lowest stone."""
    laid(canvas, lip(), LIP_AT[0], LIP_AT[1] + over)
    for name in PIECES:
        stones, along, down = piece(name)
        laid(canvas, stones, along, down + over)
