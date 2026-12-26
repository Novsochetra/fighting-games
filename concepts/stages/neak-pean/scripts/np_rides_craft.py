"""What the heroes ride and what works the rides, from ChatGPT's paintings: the dredging cradle on its
hemp ropes with the fire pot (`ride/np-cradle-0..3`), and as the Conduit's shade takes it, a step at a time
(`ride/np-cradle-jade-<step>-<beat>`), the rope above it (`ride/np-rope`) and the
raiders' lifting frame over the pit (`dress/pool-gantry`), all from `rework/o-hoist`."""
import numpy as np
from PIL import Image, ImageDraw

from np_art import graded, painting, pieces, save
from np_pools_paint import MIDDLE, far_off, things
from np_rides_flames import flame
from np_rides_matter import saved
from np_rides_paint import GREY, REWORK, brown_lined
from np_settle import settled

# the frame and the cradle hang in one picture; across, in game pixels, for the one and the other
FRAME_WIDE, CRADLE_WIDE = 256, 297
# the dry grey-brown of the raiders' bamboo bridge, where the painter's is orange
DRY, STRENGTH = (0.93, 0.96, 0.77), 0.6
# the cradle's picture starts inside its rope, whose twist comes round every nine rows; its feet stand
# at row 155 of the painting
ROPE_COLUMNS, TWIST, STARTS = (58, 63), 9, 26
# the fire pot as painted, at the deck's left end, by its corners; how much higher it burns, over every head, on a
# bamboo post lashed behind the deck; and where its mouth is then on the cradle's picture
PAINTED_POT = ((19, 135), (31, 135), (33, 138), (32, 142), (34, 144), (34, 152), (31, 155), (19, 155), (16, 152),
               (16, 145), (18, 142), (17, 138))
HIGHER = 36
POT = (24, 139 - STARTS - HIGHER)
# the lone post of `rework/o-bridge` from the lashing under the pot down, and its left top on the picture; the
# deck's far edge hides its foot
POST, STANDS = (5, 18, 20, 51), (17, 118)
# the planks that lay under the pot, from further along the deck
UNDER_POT, PLANKS_FROM = (16, 148, 37, 158), 38
# the rope the pot stood before, whose rows go on in those a twist over them: (rows, columns), and how far aside
ROPE_BEHIND, ASIDE = (slice(132, 143), slice(13, 23)), 8
# the fourth rope, whose foot the pot hid: what the painter left of it beside the pot goes; its rows go on straight in
# those three twists over them, so far aside, down to its knot, which is the one at the deck's other far corner, turned
# round: (rows, columns)
FOOT_LEFT, FOOT_FROM, FOOT_ASIDE = (slice(137, 148), slice(31, 39)), (slice(126, 134), slice(37, 45)), (-5, 11)
FAR_KNOT, KNOT_AT = (slice(144, 150), slice(99, 108)), (144, 27)
# the Conduit's shade: how much of its colour the cradle keeps, and in what light; the pot's flame still
# warms what lies this near it
KEPT, JADE, REACH, STEPS = 0.42, np.array((0.62, 0.78, 0.74)), 24, (0.4, 0.75, 1)
# its lines there are the wall's own deep jade, never black: what is darker than `LINES` is lifted toward it
DEEP, LINES = np.array((22, 41, 41)), 70
# the fire's light on what stands a little further off, the deck's left end and the hook: (column, row), reach, strength
GLOWS, GLOW = (((14, 122), 28, 0.6), ((57, 58), 13, 0.5)), np.array((1.5, 1.08, 0.7))
# the frame's own wheel hangs where the cradle's block comes up: only its three ropes stay
WHEEL, WHEEL_ROPES, KNOT = (51, 22, 92, 64), (66, 76), 50


def hung(width):
    """The two things of the painting: the frame, and the cradle."""
    return pieces(painting(str(REWORK / 'o-hoist.png'), width=width, colours=28))[:2]


# the raiders of the camp stand before the frame, brown before brown: how light it is behind them, and how calm
BEHIND_THEM, CALM = 0.84, 0.18


def gantry():
    frame = np.asarray(hung(FRAME_WIDE)[0]).copy()
    left, top, right, foot = WHEEL
    kept = frame[top:KNOT, slice(*WHEEL_ROPES)].copy()
    frame[top:foot, left:right] = 0
    frame[top:KNOT, slice(*WHEEL_ROPES)] = kept

    return far_off(graded(brown_lined(Image.fromarray(frame)), [part * BEHIND_THEM for part in DRY], STRENGTH), CALM, 28, MIDDLE)


def cradle():
    return settled(graded(brown_lined(hung(CRADLE_WIDE)[1]), DRY, STRENGTH))


def post():
    """The painted post in the cradle's own bamboo, without the broken arm at its head."""
    whole = things('o-bridge', 307, 40)[3]

    return brown_lined(graded(whole.crop(POST), (1, 0.97, 0.74), 0.8))


def mended(bare):
    """The front rope whole again where the pot hid a strand of it."""
    values = np.asarray(bare).copy()
    rows, columns = ROPE_BEHIND
    above = values[rows.start - TWIST:rows.stop - TWIST, columns.start + ASIDE:columns.stop + ASIDE]
    part = values[rows, columns]
    gone = (part[..., 3] == 0) & (above[..., 3] > 0)
    part[gone] = above[gone]

    return Image.fromarray(values)


def knotted(bare):
    """The rope the pot hid, taut down to a knot of its own on the deck's far edge."""
    values = np.asarray(bare).copy()
    rows, columns = FOOT_FROM
    aside, down = FOOT_ASIDE
    values[FOOT_LEFT] = 0
    strand = values[FOOT_FROM].copy()
    over(values[rows.start + down:rows.stop + down, columns.start + aside:columns.stop + aside], strand)
    knot = values[FAR_KNOT][:, ::-1].copy()
    top, left = KNOT_AT
    over(values[top:top + knot.shape[0], left:left + knot.shape[1]], knot)

    return Image.fromarray(values)


def over(part, piece):
    solid = piece[..., 3] > 0
    part[solid] = piece[solid]


def lifted(whole):
    """The pot off the deck and up on its post, over the heads of whoever fights there."""
    mask = Image.new('L', whole.size)
    ImageDraw.Draw(mask).polygon(PAINTED_POT, fill=255, outline=255)
    empty = Image.new('RGBA', whole.size)
    pot = Image.composite(whole, empty, mask)
    left, top, right, foot = UNDER_POT
    planks = whole.crop((PLANKS_FROM, top, PLANKS_FROM + right - left, foot))
    out = empty.copy()
    out.alpha_composite(post(), STANDS)
    out.alpha_composite(planks, (left, top))
    out.alpha_composite(knotted(mended(Image.composite(empty, whole, mask))))
    out.alpha_composite(pot.crop((0, HIGHER, whole.width, whole.height)))

    return out


def jade_lined(stone):
    lit = np.clip(stone @ GREY / LINES, 0, 1)[..., None]

    return stone * lit + DEEP * (1 - lit)


def in_shade(body, share):
    """The cradle some way into the jade shade, warm in rings where its pot burns."""
    values = np.asarray(body).astype(float)
    rows, columns = np.indices(values.shape[:2])
    grey = (values[..., :3] @ GREY)[..., None]
    dim = jade_lined((grey + (values[..., :3] - grey) * KEPT) * JADE)
    for (column, row), reach, strength in GLOWS:
        ring = np.hypot(columns - column, rows - row) / reach
        dim *= 1 + (GLOW - 1) * np.select([ring < 0.5, ring < 0.8, ring < 1], [strength, strength * 0.66, strength * 0.33], 0)[..., None]

    away = np.hypot(columns - POT[0], rows - POT[1]) / REACH
    near = np.select([away < 0.5, away < 0.7, away < 0.85, away < 1], [0.8, 0.6, 0.4, 0.2], 0)
    much = (share * (1 - near))[..., None]
    values[..., :3] = values[..., :3] * (1 - much) + dim * much

    return settled(Image.fromarray(values.round().astype(np.uint8)), 0.022)


def build():
    whole = lifted(cradle())
    left, right = ROPE_COLUMNS
    saved(whole.crop((left, STARTS - TWIST, right, STARTS)), 'np-rope', 16)
    body = whole.crop((0, STARTS, whole.width, whole.height))
    for beat in range(4):
        saved(flame(body, POT, beat), f'np-cradle-{beat}', 48)
        for step, share in enumerate(STEPS):
            # the hoist is out of its first two shades before the flame's last beat
            if beat < 3 or step == len(STEPS) - 1:
                saved(flame(in_shade(body, share), POT, beat), f'np-cradle-jade-{step}-{beat}', 48)

    save(gantry(), 'dress/pool-gantry.png')
