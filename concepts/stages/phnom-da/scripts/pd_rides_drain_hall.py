"""The great drain the terraces stand on, as the hoist passes it: an arcade of their own brick in the dark, another far
off in the haze, a shaft of day with a thin fall and an egret in it, and the flood on the floor of it all."""
import numpy as np
from PIL import Image

import pd_fx_falls as falls
from pd_art import BACKDROPS, graded
from pd_fx_tools import wavy
from pd_rides_hoist_water import shaft_look
from pd_water import whole

WIDE, TALL, WATER = 240, 216, 128
HAZE = ((60, 54, 56), (84, 78, 74), (112, 106, 94), (142, 138, 118), (170, 168, 144), (192, 190, 164))
FAR = dict(face=(118, 108, 92), shade=(94, 84, 76), light=(158, 148, 122), pitch=34, pier=9, crown=76)
# one of the near arches stands with its middle on the middle of the gap
MIDDLE = 112
NEAR = (0.5, 0.46, 0.5)
ARCADE = dict(first=12, wide=152, middle=50, spring=68, ring=29.5)
PLAIN = (0, 84, 112, 148)  # nothing but brick, on the terraces' last wall
DAY = np.array((244, 236, 200), float)
FALL = dict(x=129, wide=7, top=64)
# on its one leg, its neck drawn up in an S, dark against the light
EGRET = ('...11......', '11111......', '...11......', '....11.....', '....11.....', '...11......', '...1111....',
         '...1111111.', '....1111111', '.....11111.', '......11...', '......2....', '......2....', '......2....',
         '.....22....')


def haze():
    """Lighter toward the water, in level steps with drawn-out edges."""
    rows = np.arange(TALL)[:, None] + wavy((TALL, WIDE), 60, 5, 811) * 5
    steps = np.clip(np.interp(rows, [20, WATER], [0, len(HAZE) - 0.6]).round(), 0, len(HAZE) - 1).astype(int)

    return np.array(HAZE, float)[steps]


def far_arcade(out):
    """The hall's other side, flat and pale, its piers lit from the left."""
    pitch, pier, crown = FAR['pitch'], FAR['pier'], FAR['crown']
    half = (pitch - pier) / 2
    rows, columns = np.mgrid[0:TALL, 0:WIDE]
    across = (columns - MIDDLE + pitch / 2) % pitch - pitch / 2
    arch = np.where(rows < crown + half, np.hypot(across, rows - crown - half) < half, np.abs(across) < half)
    solid = ~arch & (rows < WATER)
    out[solid] = FAR['face']
    joint = (rows % 5 == 0) & ((columns + rows // 5 * 7) % 19 < 6)
    out[solid & joint] = FAR['shade']
    out[solid & (across > half) & (across < half + 2)] = FAR['light']
    out[solid & (across < -half) & (across > -half - 2.5)] = FAR['shade']


def bare_wall():
    """The terraces' plain brick, run on without its own coping or drains."""
    left, top, right, bottom = PLAIN
    face = np.asarray(Image.open(BACKDROPS / 'terraces/vault-last.png').convert('RGBA'))[top:bottom, left:right]
    out = np.zeros((WATER, WIDE, 4), np.uint8)
    for row in range(WATER):
        out[WATER - 1 - row] = face[(-1 - row) % len(face)][np.arange(WIDE) % (right - left)]

    return out


def near_arcade():
    """The terraces' own vault in the dark: its rings and piers, on a wall of the same bricks."""
    spec = ARCADE
    court = np.asarray(Image.open(BACKDROPS / 'terraces/vault-court.png').convert('RGBA'))
    bay = court[:, spec['first'] : spec['first'] + spec['wide']]
    shift = MIDDLE - (spec['middle'] - spec['first'])
    bay = bay[-WATER:, (np.arange(WIDE) - shift) % spec['wide']]
    rows, columns = np.mgrid[0 : len(bay), 0:WIDE]
    rows += WATER - len(bay)
    pitch = spec['wide'] // 2
    across = (columns - MIDDLE + pitch / 2) % pitch - pitch / 2
    ring = np.hypot(across, rows - spec['spring']) <= spec['ring']
    own = ring | (rows >= spec['spring'] - 4)

    out = bare_wall()
    out[-len(bay):][own] = bay[own]
    dim = np.interp(np.arange(WATER), [0, 34, 60], [0.45, 0.8, 1])[:, None, None]
    out = np.asarray(graded(Image.fromarray(out), NEAR)).copy()
    out[..., :3] = (out[..., :3] * dim).astype(np.uint8)

    return out


def beam(out):
    """A shaft of the day through the hole, in two whole steps, wider as it comes down."""
    rows, columns = np.mgrid[0:TALL, 0:WIDE]
    down = np.clip((rows - 50) / (WATER - 50), 0, 1)
    away = np.abs(columns - (128 - down * 30)) / (7 + down * 9)
    for reach, share in ((1.0, 0.3), (0.55, 0.32)):
        inside = (away < reach) & (rows < WATER)
        out[inside] += (DAY - out[inside]) * share


def fallen_block(out):
    """A stone out of the crown lying in the light, the egret on it."""
    for row in range(6):
        left, right = 92 + max(0, 2 - row), 108 - max(0, 1 - row)
        out[WATER - 6 + row, left:right] = (206, 196, 160) if row == 0 else (150, 134, 108) if row < 4 else (104, 92, 80)
    for row, line in enumerate(EGRET):
        for column, spot in enumerate(line):
            if spot != '.':
                out[WATER - 6 - len(EGRET) + row, 95 + column] = (92, 84, 76) if spot == '1' else (62, 54, 52)


def water(out, frame):
    """The flood on the hall's floor: what stands over it lies in it, squashed, torn and darker the deeper."""
    tall = TALL - WATER
    sheet = np.asarray(whole(shaft_look(), frame))[8 : 8 + tall, 60 : 60 + WIDE, :3].astype(float)
    down = np.arange(tall)
    swing = np.round(np.sin(down * 1.3 + frame * np.pi / 2) * np.minimum(down / 9, 2.4)).astype(int)
    over = out[np.maximum(WATER - 1 - down * 2, 0)]
    mirrored = np.stack([np.roll(row, shift, axis=0) for row, shift in zip(over, swing)])
    share = np.clip(0.62 - down * 0.008, 0, 1)[:, None, None]
    grey = sheet.mean(-1)
    lines = (grey > grey.mean(1, keepdims=True) + 11)[..., None]
    mixed = sheet * (1 - share) + mirrored * share * np.array((0.92, 0.86, 0.76))
    out[WATER:] = np.where(lines, np.maximum(mixed, sheet * 1.15), mixed)
    out[WATER] = np.minimum(out[WATER] * 1.18, 255)


def lay(out, piece, left, top):
    height, width = piece.shape[:2]
    spot = out[top : top + height, left : left + width]
    share = piece[..., 3:] / 255
    spot += (piece[..., :3] - spot) * share


def hall(frame):
    out = haze()
    far_arcade(out)
    beam(out)
    fall = np.asarray(falls.picture(falls.whole(FALL['wide'], WATER - FALL['top'], frame, 77))).astype(float)
    lay(out, fall, FALL['x'] - fall.shape[1] // 2, FALL['top'])
    fallen_block(out)
    lay(out, near_arcade().astype(float), 0, 0)
    water(out, frame)

    return np.dstack([np.clip(out, 0, 255), np.full((TALL, WIDE), 255.0)]).astype(np.uint8)


def pictures():
    frames = [Image.fromarray(hall(frame)) for frame in range(4)]
    # one palette for all four, so that nothing but the water stirs
    sheet = Image.new('RGB', (WIDE * 4, TALL))
    for i, frame in enumerate(frames):
        sheet.paste(frame.convert('RGB'), (WIDE * i, 0))
    sheet = sheet.quantize(48, method=Image.Quantize.MEDIANCUT, kmeans=2, dither=Image.Dither.NONE).convert('RGBA')

    return {f'ride/hoist-hall-{i}': sheet.crop((WIDE * i, 0, WIDE * (i + 1), TALL)) for i in range(4)}
