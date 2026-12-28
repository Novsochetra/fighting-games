"""Two back walls built from pictures of `chatgpt/`: `fallen-hall` for the heart, `stone-rows` for the
yard, set to the light and the air of their own zones."""
import numpy as np
from PIL import Image

from bc_fit import shrunk
from bc_kit_shade_air import few, into_air, round_lamp, shaft, tinted, warmed
from bc_kit_shade_heart import wall as heap_wall
from bc_kit_shade_matter import noise, ramp, stacked
from bc_kit_shade_stacks import wall as stacks_wall
from bc_kit_shade_yard import RAMPS as YARD, SPEC as YARD_SPEC
from bc_layers_temple_read import asked, read

WIDE, TALL = 384, 208
# the hall's floor, its rows of seated figures and its plain courses, in the picture's own 540 pixels
FLOOR, FIGURES, PLAIN = 157, (92, 123), (124, 149)
BAYS = ((40, 87), (111, 159), (181, 229), (252, 300), (324, 364), (398, 442), (465, 513))
CLEAN = 2
LAMP = ramp('#33383a', '#6b4a2c', '#b8742f', '#eda94a', '#ffe09a', '#fff8dc')
# a lamp of the yard's workers: a ring, a cap, its glass and its foot
LANTERN = ('...2222...', '..2....2..', '..2.11.2..', '..111111..', '.11111111.', '..034430..', '..045540..', '..045540..', '..045540..', '..034430..', '.12222221.', '.11111111.')
LANTERNS = (89, 311)
# a candle in a clay bowl, as the picture has three
CANDLE = ('...4...', '..354..', '..355..', '...5...', '..454..', '..444..', '.13331.', '1222221', '.11111.')
CANDLES = (87, 194, 301)


def plain_bays(hall):
    """The rows of holy figures give way to plain courses: a fight goes on right before this wall."""
    out, (top, foot) = hall.copy(), FIGURES
    first, last = BAYS[CLEAN]
    courses = hall[PLAIN[0]:PLAIN[1], first:last]
    courses = np.concatenate([courses, courses])[:foot - top]
    for i, (left, right) in enumerate(BAYS):
        out[top:foot, left:right] = (courses[:, ::-1] if i % 2 else courses)[:, :right - left]

    return out


def browned(picture, share=0.72):
    """The hall's red bricks go to the grey-brown of the heap."""
    out = picture.astype(float)
    red, green, blue = out[..., 0], out[..., 1], out[..., 2]
    where = (red > green * 1.3) & (red < 200)
    grey = (red * 0.4 + green * 0.45 + blue * 0.15)[..., None] * np.array([1.08, 1.0, 0.84])
    out[..., :3] = np.where(where[..., None], out[..., :3] * (1 - share) + grey * share, out[..., :3])

    return np.clip(out, 0, 255).astype(np.uint8)


def smaller(picture, wide):
    return np.asarray(shrunk(Image.fromarray(picture), width=wide)).copy()


def heart():
    """A buried hall: seven bays of pillars, roots through its roof, teal light in two shafts, candles."""
    hall = browned(plain_bays(np.asarray(read('fallen-hall', 540, colours=64)))[:FLOOR])
    hall = smaller(hall, WIDE)
    high, wide = hall.shape[:2]
    above = into_air(heap_wall()[-TALL:, :wide], (30, 62, 66), 0.6)
    over = np.arange(TALL)[:, None] < TALL - high + 3 + noise((wide, 8), (9, 8), 3)[0] * 3
    art = np.zeros((TALL, wide, 4), np.uint8)
    art[TALL - high:] = hall
    art = into_air(np.where(over[..., None], above, art), (92, 142, 134), 0.36)
    for head, foot, wides, share in (((66, TALL - 101), (110, TALL - 1), (14, 27), 0.5), ((204, TALL - 92), (234, TALL - 1), (10, 21), 0.4)):
        art = tinted(art, shaft((wide, TALL), head, foot, wides, 5), (176, 236, 208), share)
    for x in CANDLES:
        art = warmed(art, round_lamp((wide, TALL), (x, TALL - 10), 30, x), (1.1, 0.5, -0.1))

    art = few(art, 40)
    for x in CANDLES:
        put(art, drawn(CANDLE), x - 3)

    return art


def drawn(rows):
    tones = np.array([[np.nan if mark == '.' else int(mark) for mark in row] for row in rows])
    out = np.zeros(tones.shape + (4,), np.uint8)
    solid = ~np.isnan(tones)
    out[solid] = np.concatenate([LAMP[tones[solid].astype(int)], np.full((solid.sum(), 1), 255)], 1)

    return out


def put(art, piece, x, up=0):
    """A piece with its foot `up` rows over the floor, wrapped round the sheet's end."""
    high, wide = piece.shape[:2]
    rows, columns = np.arange(TALL - up - high, TALL - up), (x + np.arange(wide)) % art.shape[1]
    keep = rows >= 0
    under = art[np.ix_(rows[keep], columns)]
    art[np.ix_(rows[keep], columns)] = stacked(under, piece[keep])


def yard():
    """Behind the stacks: more stacks on their bearers, shade in the slits, two workers' lamps left burning."""
    behind = stacks_wall(YARD_SPEC, YARD)[:TALL, :WIDE]
    art = into_air(behind, (52, 72, 84), 0.62)
    rows = np.asarray(asked('stone-rows', 48))
    for box, x, flip in (((112, 208), 318, 1), ((10, 96), 0, 0), ((428, 534), 106, 1), ((222, 319), 216, 0)):
        piece = rows[:, box[0]:box[1]]
        inked = piece[..., 3] > 0
        piece = piece[inked.any(1)][:, inked.any(0)]
        piece = piece[:, ::-1] if flip else piece
        put(art, into_air(piece, (84, 102, 110), 0.4) * (piece[..., 3:] > 0), x)

    art = into_air(art, (110, 126, 130), 0.14)
    for x in LANTERNS:
        art = warmed(art, round_lamp((WIDE, TALL), (x + 5, TALL - 8), 48, x), (0.8, 0.36, -0.05))

    art = few(art, 40)
    for x in LANTERNS:
        put(art, drawn(LANTERN), x)

    return art
