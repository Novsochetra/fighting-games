"""What moves in the fall: the ridge's stones turning over as they go down with him, the dust they raise,
the motes in the evening that comes in, and her light in the last door of the buried hall."""
import numpy as np
from PIL import Image, ImageDraw

from bm_art import BACKDROPS, home_of
from bm_glow import threshold
from bm_inks import HER_LIGHT
from bm_kit_matter import noise, paint, ramp
from bm_scene_fall_light import LAST, LEAN, RIDGE
from bm_scene_fall_stones import outline
from bm_scene_roofs_tones import toned

BEATS, TURNS = 4, 8
FLECK = ((255, 246, 208), (253, 219, 124), (233, 185, 87))
# from the blue under a stone to the sun on its upper left
STONE = ramp('#14283d', '#3a4a55', '#6d5f4a', '#a67c42', '#d3a04b', '#f0c462', '#fde291')
BILLOW = ramp('#8d8d7a', '#b5a47b', '#d6bf88', '#eed8a0', '#fcedc0')


def shard(across, seed, turn):
    """A broken stone of the ridge `across` wide, turned so far round; the sun stays where it is."""
    random = np.random.default_rng(seed)
    count = int(random.integers(5, 8))
    angles = np.sort(random.uniform(0, 0.7, count) + np.arange(count)) * 2 * np.pi / count + turn
    reach = across / 2 * random.uniform(0.66, 1, count)
    size = across + 4
    corners = [(size / 2 + np.cos(at) * far, size / 2 + np.sin(at) * far * 0.8) for at, far in zip(angles, reach)]

    picture = Image.new('L', (size, size))
    ImageDraw.Draw(picture).polygon(corners, fill=255)
    there = np.asarray(picture) > 0

    y, x = np.mgrid[0:size, 0:size] - size / 2 + 0.5
    # two faces that meet in an edge across it, the upper one in the sun
    upper = x * np.sin(turn + seed) + y * np.cos((turn + seed) * 0.5) * 1.4 + y < 0
    tone = np.where(upper, 4.2, 2.2) - (x * 0.6 + y * 0.8) / across * 2.2 + noise((size, size), (4, 3), seed) * 0.5
    tone[outline(there)] = 0

    return Image.fromarray(paint(np.where(there, tone, np.nan), STONE))


# how wide each stone of the two lots is
NEAR, FAR = (22, 7, 13, 5, 17, 9, 4, 11), (12, 18, 5, 8, 14, 4)


def debris(seed, sizes, wide=108, tall=160):
    """The ridge's stones on their beats, each turning its own way at its own speed."""
    random = np.random.default_rng(seed)
    frames = [Image.new('RGBA', (wide, tall)) for _ in range(TURNS)]
    for place, across in enumerate(sizes):
        way = int(random.choice([-1, 1]))
        row = place * (tall - 30) // max(1, len(sizes) - 1)
        column = int(random.integers(2, wide - across - 6))
        for beat, frame in enumerate(frames):
            frame.alpha_composite(shard(across, seed * 31 + place, way * beat * 2 * np.pi / TURNS), (column, row))

    return frames


# where the middle of each puff of the collapse is, which of its shapes it starts on, its size, whether it
# is turned over: they roll off both broken ends and leave him clear
PUFFS = ((32, 44, 0, 1, False), (126, 45, 2, 1, True), (18, 26, 3, 0, True), (143, 24, 1, 0, False), (60, 43, 2, 0, False), (99, 44, 0, 0, True), (40, 15, 1, 0, False), (118, 10, 0, 0, True))
SHAPES = (2, 3, 4, 3)


def puff(size, shape, turned):
    """A round one: the picture of dust on a floor, and under it the same again upside down and lower."""
    name = 'dust' if size else 'dust-small'
    upper = Image.open(home_of(BACKDROPS / f'fx/{name}-{shape}.png')).convert('RGBA')
    upper = upper.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if turned else upper
    lower = np.asarray(upper.transpose(Image.Transpose.FLIP_LEFT_RIGHT))[::-2]
    out = Image.new('RGBA', (upper.width, upper.height + lower.shape[0] - 3))
    out.alpha_composite(toned(Image.fromarray(lower.copy()), BILLOW[:3], 90, 205), (0, upper.height - 3))
    out.alpha_composite(toned(upper, BILLOW, 90, 205))

    return out


def collapse(wide=160, tall=72):
    """The dust the ridge goes up in, rolling: it is whole on every beat, and the ride thins it out."""
    frames = []
    for beat in range(BEATS):
        frame = Image.new('RGBA', (wide, tall))
        for x, y, first, size, turned in PUFFS:
            one = puff(size, SHAPES[(first + beat) % BEATS], turned)
            frame.alpha_composite(one, (max(0, x - one.width // 2), max(0, y - one.height // 2 - beat % 2)))

        frames.append(frame)

    return frames


def motes(left=-40, top=150, wide=150, tall=246, count=46):
    """Specks in the rays, going down them a little on each beat, and the glints on the lotus's rim."""
    random = np.random.default_rng(21)
    starts = random.uniform(-36, LAST, count)
    rows = random.uniform(top - RIDGE, top - RIDGE + tall, count)
    frames = []
    for beat in range(BEATS):
        pixels = np.zeros((tall, wide, 4), np.uint8)
        for number, (start, down) in enumerate(zip(starts, rows)):
            row = (down - 6 + beat * 3) % tall
            x = int(start + (row + top - RIDGE) * LEAN - left + np.sin(beat * 1.6 + number))
            if 0 <= x < wide and (number + beat) % 5:
                pixels[int(row), x] = (*FLECK[(number + beat) % 3], 255)

        frames.append(glinting(pixels, beat, left, top))

    return frames


# on the lotus's lit side: where a star of light stands on each beat, and how far it reaches
GLINTS = {0: ((49, 303, 3),), 1: ((49, 303, 1), (58, 326, 2)), 2: ((44, 330, 3),), 3: ((44, 330, 1), (64, 296, 2))}


def glinting(pixels, beat, left, top):
    for x, row, reach in GLINTS[beat]:
        for step in range(-reach, reach + 1):
            tone = FLECK[min(2, abs(step))]
            pixels[row - top, x - left + step] = (*tone, 255)
            pixels[row - top + step, x - left] = (*tone, 255)

    return Image.fromarray(pixels)


def her():
    """A pale light no bigger than a hand, breathing, with the door's frame just caught by it."""
    frames = []
    y, x = np.mgrid[-15:16, -11:12]
    for reach, rise in ((9, 0), (10, 0), (11, -1), (10, -1)):
        far = np.hypot(x, (y - rise) * 0.9)
        pixels = np.zeros((*far.shape, 4), np.uint8)
        for limit, tone, share in ((reach, 2, 0.35), (reach * 0.62, 2, 0.8), (3.6, 3, 1), (2.3, 4, 1), (1.2, 5, 1)):
            there = (far < limit) & (threshold(*far.shape) < share)
            pixels[there] = (*HER_LIGHT[tone].astype(int), 255)

        frames.append(Image.fromarray(pixels))

    return frames
