"""What is under the road of the Rubble Field: the sunken court seen down through the pit of the old spans
and between the posts of the raiders' stage."""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_scene_field_ferns import creeper
from bm_scene_field_leaves import bank
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_roots import limb
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF, ROOT_BARK, THICKET, picture

# the air of the pit, from the shade under its brink to the mist on its floor
DEPTH = ramp('#142f2e', '#1b3f3b', '#265249', '#386a5a', '#54886d', '#7da97e', '#afc790')
# the picture's left edge stands at PIT_AT in the zone: it goes from the vault under the library's terrace on
# below the old spans and between the posts of the raiders' stage
PIT_AT, PIT, BRINK = 868, (316, 72), 12


def layered(light, tones):
    """A field of light in the steps of a ramp, their edges broken as leaves and stones break them."""
    steps = light * (len(tones) - 1)
    level = np.floor(steps + 0.34 * noise(light.shape[::-1], (7, 4), 9) + 0.2 * noise(light.shape[::-1], (3, 2), 10) + 0.5)

    return tones[np.clip(level, 0, len(tones) - 1).astype(int)]


# a pillar's own width, and from one to the next
BAY = 13


def colonnade(out, foot, tall, places, tone, lit):
    """A far gallery, small with its distance: pillars, a lintel still on some pairs of them, the others
    broken off."""
    for x, share, roofed in places:
        top = foot - round(tall * share)
        body = (tone + lit) / 2
        for column, step in enumerate((lit, body, body, tone, tone)):
            out[top:foot, x + column] = step

        # one drum of it on the next, and the stone it stands on
        out[foot - round(tall * 0.42), x:x + 5] = tone
        out[foot - 2:foot, x - 1:x + 6] = tone
        out[foot - 2, x - 1:x + 5] = lit
        if share < 0.95:
            # broken off aslant
            for down in range(3):
                out[top + down, x + 1 + down * 2:x + 5] = out[top - 1, x + 3]
        else:
            out[top:top + 3, x - 1:x + 6] = tone
            out[top, x - 2:x + 7] = out[top + 1, x - 1:x + 3] = lit

        if roofed:
            end = x + BAY + 6
            out[top - 6:top, x - 2:end] = body
            out[top - 6, x - 2:end] = lit
            out[top - 4, x - 2:end] = out[top - 1, x - 2:end] = tone
            out[top - 6:top - 3, end - 2:end] = out[top - 7, end - 1]


def pit():
    """Seen under the boards and through their gaps: a drop with mist at its foot and a drowned court in the
    mist, the vault's own pillars before it on the left, the leaves of its far brink along the top."""
    width, tall = PIT
    y, x = np.mgrid[0:tall, 0:width]
    down = (y - BRINK - 4 + 5 * noise((width, tall), (44, 16), 3)) / (tall - BRINK - 12)
    middle = 1 - np.abs(x - 118) / 118
    light = np.clip(down * 1.04 * np.clip(middle * 1.7, 0.12, 1) - 0.02, 0, 1)
    out = layered(light, DEPTH)
    colonnade(out, 56, 28, FURTHER, DEPTH[3], DEPTH[5])
    colonnade(out, 64, 21, NEARER, DEPTH[2], DEPTH[6])
    whole = picture(out, y >= BRINK)
    whole.alpha_composite(shown(hanging_roots(), ROOT_BARK))

    whole.alpha_composite(shown(far_brink(), THICKET))
    slope = heap(width, tall, [(0, 110), (166, 92), (180, 70), (196, 58), (222, 50), (250, 56), (280, 44), (316, 38)], 32)
    whole.alpha_composite(shown(slope * 0.6, HEAP_STONE))
    whole.alpha_composite(shown(mossy(slope, 6, 0.6, 5), NEAR_LEAF))
    whole.alpha_composite(vault())
    hung(whole)

    return whole


# (its left side, how much of it stands, whether its lintel lies on it still)
FURTHER = [(66, 0.7, False), (79, 1, True), (92, 1, False), (106, 0.55, False), (120, 1, True), (133, 1, True), (146, 1, False)]
NEARER = [(98, 0.7, False), (112, 1, True), (125, 1, False), (157, 0.6, False)]
# the vault's pillars by their left sides, and the stones its ceiling is laid of
PILLARS, CEILING = (12, 42), (4, 60)
SHAFT = (0.95, 0.84, 0.74, 0.64, 0.52, 0.38, 0.24, 0.06)


def vault():
    """The mouth of the vault the library stands on: two pillars of it and their capitals, near and dark against
    the mist, the day along their left sides."""
    width, tall = PIT
    stones = np.full((tall, width), np.nan)
    first, last = CEILING
    for column in range(first, last):
        stones[BRINK:22, column] = 0.3 if column % 15 else 0.06

    stones[21, first:last] = 0.06
    for left in PILLARS:
        for column, tone in enumerate(SHAFT):
            stones[22:, left + column] = tone * 0.74

        for row, wide in ((22, 4), (23, 3), (24, 2), (25, 1)):
            stones[row, left - wide:left + len(SHAFT) + wide] = 0.62 if row == 22 else 0.4

        # where one drum of it lies on the next
        stones[[37, 52], left:left + len(SHAFT)] = 0.08
        stones[[38, 53], left:left + 5] = 0.76

    out = shown(stones, HEAP_STONE)
    out.alpha_composite(shown(mossy(stones, 21, 0.4, 3), NEAR_LEAF))

    return out


ROOTS = [
    [(60, 16, 3), (64, 22, 2.8), (60, 34, 2.4), (68, 48, 2), (66, 64, 1.2)],
    [(78, 14, 2), (82, 19, 1.8), (80, 30, 1.4), (88, 44, 1)],
    [(204, 16, 3), (200, 24, 2.6), (197, 38, 2), (186, 52, 1.6), (182, 66, 1)],
]


def far_brink():
    """The leaves along the pit's far side: they hang over it in lobes, never along one line."""
    width, tall = PIT
    leaves = bank(width, tall, [(0, 12), (56, 8), (90, 10), (140, 5), (211, 9), (316, 6)], 71, (3, 6), (0.1, 0.6))
    column = np.arange(width)
    lobe = np.abs(np.sin(column / 9.0)) * 7 + 5 * noise((width, 16), (22, 16), 4)[0] + noise((width, 16), (3, 16), 5)[0] * 2
    leaves[np.arange(tall)[:, None] > BRINK + 3 + np.maximum(0, lobe)[None]] = np.nan

    return leaves


def hanging_roots():
    light = np.full(PIT[::-1], np.nan)
    for i, points in enumerate(ROOTS):
        limb(light, points, 50 + i, 0.55)

    return light


def hung(whole):
    """What hangs down into the pit from its brink."""
    green = np.full(PIT[::-1], np.nan)
    for x, long in ((92, 24), (110, 15), (148, 20), (170, 26), (262, 30), (300, 18)):
        creeper(green, x, 12, long, x, 0.44)

    whole.alpha_composite(shown(green, NEAR_LEAF))
