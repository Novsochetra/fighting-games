"""The wash pit's great wheel: two rims of felloes on eight spokes, bamboo tubes that go down empty, come
up full and tip into a trough, which runs out over the pit and lets the water fall in one bright curtain.

Eight frames turn it by one eighth of a turn, so it runs on for ever without a jump. Its foot stands on
the pit's floor (row 192 of the screen), 8 rows of water before it.
"""
import numpy as np

from bc_kit_shade_matter import noise
from bc_zone_yard_tools import (CANE, IRON, TIMBER, WATER, beams, finished, lashing, over, piece, timber, tones_of)

SIZE = WIDE, TALL = 108, 112
HUB = np.array([50.0, 62.0])
RIM = 45.0
FRAMES = 8
FALLS = 6
TROUGH = 31
SPOUT = 105


def at_angle(degrees, radius):
    turn = np.deg2rad(degrees)

    return HUB + radius * np.array([np.cos(turn), np.sin(turn)])


def polar():
    y, x = np.mgrid[:TALL, :WIDE] + 0.5 - np.array([HUB[1], HUB[0]])[:, None, None]

    return np.hypot(x, y), np.degrees(np.arctan2(y, x)) % 360


def rim_of(turn, radius, thick, base):
    """A ring of felloes: a dark joint where two meet, a pin on each side of it, lit toward the upper left."""
    away, angle = polar()
    local = (angle - turn) % 45
    light = np.cos(np.deg2rad(angle - 235))
    deep = radius - away
    grain = noise((720, 32), (40, 2), 5)[np.clip(deep.astype(int), 0, 31), ((angle - turn) % 360 * 2).astype(int) % 720]
    tones = base + light * 0.8 + np.where(grain > 0.45, 0.7, 0) - np.where(grain < -0.45, 0.7, 0)
    tones = np.where(deep < 1, tones + 1.1 * np.clip(light, -0.6, 1), np.where(deep > thick - 1.2, tones - 1.2, tones))
    joint = np.minimum(local, 45 - local) * np.pi / 180 * away
    tones = np.where(joint < 0.6, 0.6, np.where((np.abs(joint - 3) < 0.7) & (np.abs(deep - thick / 2) < 0.8), 5.6, tones))
    inside, edge = (deep >= 0) & (deep <= thick), (deep >= -1) & (deep <= thick + 1)

    return np.where(inside, np.clip(tones, 1, 6), np.where(edge, 0, np.nan))


def paddles(turn):
    """Float boards across the rim, which the pit's stream pushes."""
    parts = []
    for board in range(8):
        middle, out = turn + board * 45 + 22.5, np.deg2rad(turn + board * 45 + 22.5)
        side = np.array([-np.sin(out), np.cos(out)]) * 5
        foot = at_angle(middle, RIM + 1.5)
        parts.append((foot - side, foot + side, 3, 3.9))

    return beams(SIZE, parts, 60)


def spokes(turn):
    parts = [(at_angle(turn + spoke * 45, 5), at_angle(turn + spoke * 45, RIM - 6), 4.2) for spoke in range(8)]

    return beams(SIZE, parts, 40)


def stand():
    """Two braced legs to each side of the axle on a sill, in shade behind the wheel."""
    (x, y), foot = HUB, TALL - 1
    legs = [((x - 3, y), (x - 27, foot - 4), 6, 2.7), ((x + 3, y), (x + 27, foot - 4), 6, 2.4), ((x - 21, foot - 16), (x + 21, foot - 16), 4, 2.4),
            ((x - 38, foot - 2), (x + 38, foot - 2), 5, 2.6)]

    return beams(SIZE, legs, 20)


def trough():
    """A long hewn gutter from the wheel's shoulder out over the pit, on one post with a brace."""
    post = beams(SIZE, [((92, TROUGH + 8), (92, TALL - 1), 5, 2.9), ((93, TROUGH + 28), (103, TROUGH + 10), 3, 2.7)], 80)
    gutter = timber(SIZE, (62, TROUGH + 4), (SPOUT, TROUGH + 4), 8, 90, 3.9)
    for left in (89, 72):
        lashing(gutter, (left, TROUGH, left + 5, TROUGH + 8))

    return over(post, gutter)


def hub(turn):
    away, angle = polar()
    light = np.cos(np.deg2rad(angle - 235))
    wood = np.where(away < 8, np.where(away > 6.8, 3.6 + light * 1.8, 3.9 + light * 0.5), np.where(away < 9, 0, np.nan))
    iron = np.where(away < 3, 3.4 + light, np.where(away < 4, 0.2, np.nan))
    for pin in range(4):
        x, y = at_angle(turn + pin * 90 + 22, 5.6).astype(int)
        iron[y, x] = 4.6

    return wood, iron


def tube(cane, water, spot, look):
    """A bamboo tube hung by its pin: upright on its way, lying over as it pours into the trough."""
    x, y = np.round(spot).astype(int)
    if look == 'pours':
        for step in range(11):
            top = y - 2 + step // 3
            cane[top - 1:top + 7, x + step - 3] = [0, 4.6, 4.0, 3.4, 3.0, 2.2, 1.4, 0]
        cane[y - 2:y + 5, x + 7], cane[y - 2:y + 4, x - 4] = 1.2, 0
        for step in range(8):
            water[y + 2 + step, x + 8 + step // 3:x + 11 + step // 4] = 5 if step % 3 else 4

        return

    cane[y:y + 13, x - 4:x + 4] = np.array([0, 5, 4.4, 3.8, 3.4, 2.6, 1.6, 0])
    cane[y, x - 3:x + 3], cane[y + 12, x - 4:x + 4] = 5, 0
    cane[(y + 4, y + 9), x - 3:x + 3] = 1.4
    cane[y + 13, x - 3:x + 3] = 0
    if look == 'full':
        water[y, x - 3:x + 3] = 4.6
        water[y - 1, x - 2:x + 1] = 5
        water[y + 13:y + 15, x + 2] = 4


def tubes(turn, pouring):
    """Those that hang, which pass behind the gutter, or the one that pours, before it."""
    cane, water = tones_of(*SIZE), tones_of(*SIZE)
    for number in range(8):
        angle = (turn + number * 45 + 22.5) % 360
        look = 'pours' if 262 <= angle < 307 else 'full' if 100 < angle < 262 else 'empty'
        if (look == 'pours') == pouring:
            tube(cane, water, at_angle(angle, RIM - 7) - (0, 3), look)

    return (cane, CANE), (water, WATER)


def stream(frame):
    """The water that lies in the gutter and runs off its end."""
    out = tones_of(*SIZE)
    out[TROUGH - 2:TROUGH + 1, 64:SPOUT] = 3
    glint = (np.arange(64, SPOUT) - frame * 3) % 12
    out[TROUGH - 2, 64:SPOUT] = np.where(glint < 4, 5, 3.6)

    return out


def wheel(frame):
    turn = frame * 45 / FRAMES
    wood = over(over(stand(), paddles(turn)), rim_of(turn, RIM, 6, 3.6))
    wood = over(over(wood, spokes(turn)), rim_of(turn, 18, 3, 3.2))
    cap, iron = hub(turn)

    return piece((over(wood, cap), TIMBER), (iron, IRON), *tubes(turn, False), (trough(), TIMBER), (stream(frame), WATER), *tubes(turn, True))


def curtain(out, frame, middle, height):
    """Strands of uneven length that run down, close together at the lip and torn into drops at the foot.
    The strands' pattern is as long as the water moves in one round, so the round closes."""
    strands = np.random.default_rng(7).random((9, 12))
    for y in range(height):
        torn = max(0, y - 18) / height
        for x in range(9):
            run = strands[x, int((y / 3.2 - frame * 2) % 12)]
            edge = abs(x - 4) / 4
            if run < torn * 0.55 + (edge > 0.9) * 0.55 + (edge > 0.7) * 0.2:
                continue
            out[y, middle - 4 + x - (y < 3) - (y < 6)] = 5 if run > 0.72 else 4 if run > 0.4 or x < 4 else 2.6


def splash(out, frame, middle, foot):
    for x, start, far in ((-8, 0, 7), (-5, 3, 10), (5, 1, 9), (9, 4, 6), (-11, 5, 4), (11, 2, 5)):
        age = (frame + start) % FALLS
        out[foot - 4 - round(far * np.sin(np.pi * age / FALLS)), middle + x + (age - 2) * (1 if x > 0 else -1) // 2] = 5

    for x in range(-11, 12):
        lump = (x * 5 + frame * (3 if x > 0 else -3)) % 7
        rise = max(0, 5 - abs(x) // 2 - (lump > 3))
        out[foot - 2 - rise:foot, middle + x] = 5 if lump < 3 else 4
        out[foot - 1, middle + x] = 3


def fall(frame, height=66, width=30):
    """What the gutter lets go, and its foam on the stone that is washed under it."""
    out = tones_of(width, height)
    curtain(out, frame, width // 2, height - 3)
    splash(out, frame, width // 2, height)

    return piece((out, WATER))


def pieces():
    return {
        'yd-wheel': {'frames': finished([wheel(frame) for frame in range(FRAMES)]), 'period': 6},
        'yd-fall': {'frames': finished([fall(frame) for frame in range(FALLS)]), 'period': 4},
    }
