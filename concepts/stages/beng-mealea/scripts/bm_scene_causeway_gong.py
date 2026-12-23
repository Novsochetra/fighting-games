"""The ferry's call (`dress/moat-gong-stand-0..7`): a bronze gong on the arm of the tall post the rope goes out from,
over the stage to the ferry's own post, a red krama tied round its head. It hangs free, with nothing but the lake behind
it, a little to and fro, and the sun runs over it; what it throws back lies on the boards and the water
(bm_scene_causeway_fire.py). One picture, its left edge `LEFT` past the zone's wall, its last row on the stage."""
import numpy as np

from bm_props_bits import beam
from bm_props_matter import blank, drawn, lay, put
from bm_sets_cut import LINE, in_zone, lined
from bm_sets_parts import stage_post, stretched

FRAMES = 8
LEFT, WIDE, TALL = 958, 194, 98
HIGH, POST = 50, 96
# the arm's row where it meets the post and at its tip, how far it reaches, and the strut under it
ARM, STRUT = ((57, 30), (6, 25)), ((46, 58), (31, 31))
MIDDLE, HUNG = 24, 58
RADIUS = 15
# the striker on its cord, its head in red cloth
STRIKER = ('.d.', '.d.', '.d.', 'kwk', 'kbk', 'kbk', 'kbk', 'kbk', 'kbk', 'kkkkk', 'krRrk', 'kRrrk', 'krrdk', '.kkk.')
SWING = (0, 0, 1, 1, 0, 0, -1, -1)
# where the light on it stands as it runs over, a frame each; elsewhere it is off it
RUNS = {4: -12, 5: -4, 6: 4, 7: 12}
STRIKER_INKS = dict(k=('new_timber', LINE), b=('new_timber', 0.7), w=('rope', 0.9), d=('rope', 0.5), r=('krama', 0.62), R=('krama', 0.86))
ROPE_FROM, ROPE_TO, SAG = (HIGH + 6, 22), (WIDE - 5, 42), 13


def gong(light_at):
    """A disc of beaten bronze from the front: a rolled rim, a worn field, a boss that takes the sun."""
    side = RADIUS * 2 + 1
    y, x = np.mgrid[-RADIUS:RADIUS + 1, -RADIUS:RADIUS + 1]
    far, turned = np.hypot(x, y), -(x * 0.6 + y * 0.8) / RADIUS
    beaten = ((x * 5 + y * 3) % 11 < 2) & ((x * 2 - y * 5) % 7 < 3)
    out = np.full((side, side), np.nan)
    field = 0.64 + turned * 0.24 - beaten * 0.1
    out = np.where(far < 15.2, 0.74 + turned * 0.42, out)
    out = np.where(far < 12.8, 0.2 - turned * 0.12, out)
    out = np.where(far < 11.6, field, out)
    out = np.where(np.abs(far - 8.4) < 0.55, field - 0.16, out)
    out = np.where(far < 5.4, 0.18, out)
    out = np.where(far < 4.7, 0.72 + turned * 1.4, out)
    if light_at is not None:
        band = np.abs(x * 0.86 + y * 0.5 - light_at)
        out = np.where((far < 11.6) & (band < 2.2), np.maximum(out, 0.98), np.where((far < 11.6) & (band < 4), np.maximum(out, 0.8), out))

    return np.clip(out, 0.06, 1)


def rope(out):
    """The ferry's rope, made fast to the tall post, down over the stage and up to the ferry's own."""
    (x0, y0), (x1, y1) = ROPE_FROM, ROPE_TO
    for x in range(x0, x1 + 1):
        share = (x - x0) / (x1 - x0)
        y = round(y0 + (y1 - y0) * share + SAG * 4 * share * (1 - share))
        out.light[y, x], out.ink[y, x] = (0.86 if x % 4 < 2 else 0.6), 'rope'
        out.light[y + 1, x], out.ink[y + 1, x] = (0.4 if x % 4 < 2 else 0.26), 'rope'


def cords(out, swing):
    """Two ropes as thick as a thumb from over the arm down through the rim, their right side in shade."""
    top, foot = 26, HUNG - RADIUS + 4
    for x in (MIDDLE - 7, MIDDLE + 7):
        for y in range(top, foot):
            at = x + round(swing * (y - top) / (foot - top))
            for by, light in ((-1, 0.0), (0, 0.9 if y % 3 else 0.6), (1, 0.62 if y % 3 else 0.36), (2, 0.0)):
                out.light[y, at + by], out.ink[y, at + by] = light, 'rope'


def tied_through(out, swing):
    """The two holes in the rim, dark, and the loop of each cord that shows in it."""
    row = HUNG - RADIUS + 3
    for x in (MIDDLE - 7 + swing, MIDDLE + 7 + swing):
        for down, light in ((0, 0.9), (1, 0.7), (2, 0.02)):
            out.light[row + down, x:x + 2], out.ink[row + down, x:x + 2] = light, 'bronze' if light < 0.1 else 'rope'


def krama(out, frame):
    """A band of red round the post's head and its two tails in the wind, the second a beat late."""
    for y in range(4, 10):
        for x in range(HIGH - 5, HIGH + 6):
            across = (x - HIGH + 5) / 10
            out.light[y, x], out.ink[y, x] = 0.84 - across * 0.4 - 0.16 * ((y + x // 3) % 3 == 0) - 0.3 * (y == 9), 'krama'

    for long, down, late in ((19, 0.62, 1.3), (15, 0.95, 0)):
        for step in range(long):
            turn = step * 0.42 - frame * 2 * np.pi / FRAMES - late
            middle = 7 + step * down + np.sin(turn) * step * 0.11
            for by in range(-2, 3 if step < long - 3 else 1):
                y, x = round(middle + by), HIGH + 5 + step
                light = 0.62 - np.cos(turn) * 0.2 - by * 0.06 + (0.14 if (step // 2 + by) % 3 == 0 else 0)
                out.light[y, x], out.ink[y, x] = (light if abs(by) < 2 else 0.06), 'krama'


def weathered(post):
    """A trunk squared by hand: long splits and streaks down its face, two knots, the sun along its left edge."""
    random = np.random.default_rng(7)
    grain = np.zeros(post.light.shape)
    for x in range(2, post.width - 2):
        row = int(random.integers(0, 12))
        while row < post.height:
            long = int(random.integers(5, 16))
            grain[row:row + long, x] = random.choice((-0.2, -0.12, 0, 0, 0.14))
            row += long + int(random.integers(0, 5))

    for x, row in ((4, 33), (6, 66)):
        grain[row:row + 3, x:x + 2] = -0.3
        grain[row - 1, x:x + 2] = 0.16

    sun = np.where(np.arange(post.width) < 3, 0.22, np.where(np.arange(post.width) > post.width - 4, -0.2, 0))
    wood = post.ink == 'new_timber'
    lit = wood & (post.light > 0.15)
    post.light[lit] = np.clip(post.light + grain + sun, 0.2, 1)[lit]

    return post


def stand(frame):
    out = blank(WIDE, TALL)
    rope(out)
    swing = SWING[frame]
    cords(out, swing)
    disc = blank(RADIUS * 2 + 1, RADIUS * 2 + 1)
    put(disc, gong(RUNS.get(frame)), 'bronze')
    lay(out, lined(disc), MIDDLE - RADIUS + swing, HUNG - RADIUS)
    tied_through(out, swing)

    beam(out, *STRUT, 4.4, 'new_timber', 5, base=0.42)
    beam(out, *ARM, 6.4, 'new_timber', 3, base=0.6)
    lay(out, lined(weathered(stretched(stage_post(), 18, POST))), HIGH - 5, TALL - POST)
    krama(out, frame)

    # the ferry's rope goes twice round the post
    for row, light in ((20, 0.92), (21, 0.6), (22, 0.3), (23, 0.86), (24, 0.5), (25, 0.24)):
        out.light[row, HIGH - 5:HIGH + 7], out.ink[row, HIGH - 5:HIGH + 7] = light - (np.arange(12) % 4 > 1) * 0.12, 'rope'

    for middle, row in ((HIGH, 29), (MIDDLE - 7, 26), (MIDDLE + 7, 27), (32, 29)):
        bound(out, middle, row)

    lay(out, drawn([row.rjust(4, '.') if len(row) < 5 else row for row in STRIKER], STRIKER_INKS), HIGH - 12, 36)

    return in_zone(out, 'moat')


def bound(out, middle, row):
    """Rope crosswise where two timbers meet or a cord goes over one."""
    for step in range(-3, 4):
        for y in (row + step // 2, row + 1 - step // 2):
            out.light[y, middle + step], out.ink[y, middle + step] = (0.9 if step % 2 else 0.55), 'rope'
