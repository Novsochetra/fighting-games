"""What several of the set pieces share, drawn at the game's own size: the block a rope runs over, a
post made longer or shorter, a clay lamp with its flame."""

from bm_props_matter import Drawing, blank, drawn, lay
from bm_sets_cut import LINE, cut, matter, rows

# a wheel between two cheeks, seen from its flat side: the rope lies over its top, on row ROPE_ROW
PULLEY = (
    '.....rRRrRr.....',
    '...rrkkkkkkrr...',
    '..rkkISTTDskkr..',
    '..kIikSTTDkidk..',
    '.kIiikSTTDkiidk.',
    '.kIikISTTDskidk.',
    'kIikIiSTTDiskidk',
    'kIikiiSiTDddkidk',
    'kIikiiSTkDddkddk',
    'kiikidSTTDddkddk',
    '.kiikdSTTDdkddk.',
    '.kiiikSTTDkdddk.',
    '..kiikSTTDkddk..',
    '...kkdSTTDdkk...',
    '.....kSTTDk.....',
    '.....kSTTDk.....',
)
PULLEY_INKS = dict(
    k=('new_timber', LINE), r=('rope', 0.55), R=('rope', 0.95), S=('new_timber', 0.86), T=('new_timber', 0.64),
    D=('new_timber', 0.4), I=('iron', 0.9), i=('iron', 0.64), d=('iron', 0.42), s=('iron', 0.5),
)
ROPE_ROW = 1
ROPE = dict(r=('rope', 0.95), m=('rope', 0.62), d=('rope', 0.36), k=('rope', LINE))
STRAND = ('krmdk', 'kmdrk', 'kdrmk')


def pulley():
    return drawn(PULLEY, PULLEY_INKS)


def lashing(tall):
    """A rope drawn tight down the face of something, a dark line on each side."""
    return drawn([STRAND[y % 3] for y in range(tall)], ROPE)


def stretched(drawing, at, wanted):
    """A post as tall as wanted: rows of its plain middle, from `at` on, laid again or left out."""
    more = wanted - drawing.height
    if more <= 0:
        return rows(drawing, [(0, at), (at - more, drawing.height)])

    middle = [(at, min(at + 8, at + more - done)) for done in range(0, more, 8)]

    return rows(drawing, [(0, at), *middle, (at, drawing.height)])


def stage_post():
    """The right post of the gong's frame: 11 wide, 40 tall, wrapped with rope at head and foot."""
    return matter(cut('raft', (78, 76, 89, 116)), 'new_timber rope')


def bollard():
    """The same post cut short to moor a boat by."""
    return rows(stage_post(), [(0, 7), (31, 40)])


def with_ink(drawing, box, ink):
    """A part of a cut painting that its colours put in the wrong ink."""
    left, top, right, foot = box
    part = drawing.ink[top:foot, left:right]
    part[part != ''] = ink

    return drawing


def over(size, *parts):
    """(drawing, x, y) laid one over the other on a clear picture of this size."""
    out = blank(*size)
    for drawing, x, y in parts:
        lay(out, drawing, x, y)

    return out


def flipped(drawing):
    return Drawing(drawing.light[:, ::-1].copy(), drawing.ink[:, ::-1].copy())


# a bowl of oil on the edge of a deck, its wick over the lip
LAMP = ('..kkkkkkk..', '.kccccmmdk.', 'kCkkkkkkkdk', 'kCcccmmmddk', '.kcmmmmddk.', '..kkmmdkk..', '..kcmmddk..', '..kkkkkkk..')
LAMP_INKS = dict(k=('clay', LINE), C=('clay', 0.95), c=('clay', 0.74), m=('clay', 0.54), d=('clay', 0.34))
FLAMES = (
    ('..y..', '..w..', '.ywo.', '.wwo.', '.owo.'),
    ('.....', '..yo.', '.ywo.', '.wwy.', '.owo.'),
    ('.y...', '.yo..', '.wwo.', '.wwo.', '.owo.'),
    ('.....', '..y..', '.wyo.', '.wwo.', '.owo.'),
)
FLAME_INKS = dict(w=('flame', 0.95), y=('flame', 0.74), o=('flame', 0.5))


def lamp():
    return drawn(LAMP, LAMP_INKS)


def flame(frame):
    return drawn(FLAMES[frame], FLAME_INKS)
