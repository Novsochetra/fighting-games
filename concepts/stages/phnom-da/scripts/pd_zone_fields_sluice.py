"""The old sluice's gate: a board of planks hauled up between two sandstone piers by the windlass on
their beam; with the parts of its stone."""
import numpy as np

from pd_kit_matter import noise, paint, ramp
from pd_zone_fields_stone import DAY, DEEP, arch, laid, lintel, pier
from pd_zone_fields_tools import INK, bezier, blank, bodied, line, picture

WOOD = ramp('#1f1c1a', '#38302a', '#54473a', '#71604c', '#8f7b61', '#ad977a', '#cbb798')
ROPE = ((196, 172, 124), (128, 104, 70))
IRON = ((118, 114, 104), (62, 58, 54))


def boards(wide, tall, seed):
    """The gate's own boards, upright, two battens across them, their feet rotted uneven."""
    random = np.random.default_rng(seed)
    tones = np.full((tall, wide), np.nan)
    left = 0
    while left < wide:
        plank = min(int(random.integers(6, 9)), wide - left)
        foot = tall - int(random.integers(0, 4))
        grain = noise((16, tall), (2, 9), seed + left)[:, :plank]
        tones[:foot, left:left + plank] = 2.9 + random.normal(0, 0.35) + grain[:foot] * 0.8
        tones[:foot, left] += 0.9
        tones[:foot, left + plank - 1] = 0.6
        left += plank
    for top in (6, tall - 13):
        tones[top:top + 5] = 3.9 + noise((max(wide, 16), 5), (7, 3), seed + top)[:, :wide] * 0.5
        tones[top] = 5
        tones[top + 4] = 0.5
        tones[top + 2, 3::9] = 0.6
    tones[:, 0] = np.where(np.isnan(tones[:, 0]), np.nan, 0.4)
    tones[:, -1] = np.where(np.isnan(tones[:, -1]), np.nan, 0)
    wet = np.arange(tall)[:, None] > tall - 12

    return paint(np.where(wet, tones - 0.9, tones), WOOD)


def roped(out, start, end):
    line(out, (start[0] + 1, start[1]), (end[0] + 1, end[1]), ROPE[1])
    line(out, start, end, ROPE[0])
    for step in range(start[1], end[1], 3):
        out[step, start[0]] = (*ROPE[1], 255)

    return out


TIMBERS = [tuple(int(channel) for channel in WOOD[i]) for i in (6, 5, 4, 3, 2, 1, 0)]
GRIP = [tuple(int(channel) for channel in WOOD[i]) for i in (6, 5, 3, 1)]


def drum(out, left, right, top):
    """The windlass between the piers, seen from its side: a turned log on an iron axle, the gate's two
    ropes wound on it, a toothed collar at its left end with the pawl that holds it."""
    tall = 9
    shade = np.array((1.6, 5.2, 4.8, 4.0, 3.4, 2.8, 2.0, 1.2, 0.2))
    grain = noise((64, 16), (9, 2), 44)[:tall, :right - left] * 0.6
    out[top:top + tall, left:right] = paint(shade[:, None] + grain, WOOD)
    out[top + 4, left - 6:left] = (*IRON[0], 255)
    out[top + 4, right:right + 6] = (*IRON[0], 255)
    out[top + 5, left - 6:left] = out[top + 5, right:right + 6] = (*IRON[1], 255)
    for x in (left - 7, right + 5):
        out[top + 2:top + 7, x:x + 4] = (*IRON[1], 255)
        out[top + 2, x:x + 4] = out[top + 3, x] = (*IRON[0], 255)
    for start, wide in ((left + 7, 8), (right - 13, 7)):
        for x in range(start, start + wide):
            for row in range(-1, tall + 1):
                slant = (x + row // 3) % 2
                out[top + row, x] = (*(ROPE[slant] if 0 <= row < tall - 2 else INK if row in (-1, tall) else ROPE[1]), 255)
    for row in range(-3, tall + 3):
        tooth = 1 if row % 3 else 0
        out[top + row, left:left + 3 + tooth] = (*IRON[0 if row < 3 else 1], 255)
        out[top + row, left + 3 + tooth] = (*INK, 255)
    line(out, (left + 5, top - 5), (left + 9, top - 9), IRON[1])
    line(out, (left + 5, top - 4), (left + 9, top - 8), INK)

    return out


def crank(out, x, row):
    """The handle on the axle's left end, outside the pier: an iron arm let down, its wooden grip toward
    the eye."""
    for step in range(13):
        at = x - round(step * 0.25)
        out[row + step, at:at + 2] = [(*IRON[0], 255), (*IRON[1], 255)]
    for i, tone in enumerate(GRIP):
        out[row + 12 + i, x - 7:x - 1] = (*tone, 255)
    out[row - 1:row + 2, x:x + 3] = (*IRON[1], 255)

    return out


POSTS_AT, BEAM = ((13, 21), (57, 22)), (9, 71)


def gate():
    """The gate, seen past the lintel: the frame stands on the channel's floor and rises over the road,
    a windlass between its piers under their beam; the board is hauled half up on two ropes, the sky
    over it, and under it the light of the fields behind. 126 tall."""
    out = blank(76, 126)
    for i, row in enumerate(range(80, 126)):
        tone = DAY[max(0, 3 - i // 5)] if i < 14 else DEEP[min(3, 1 + (i % 7 == 0))]
        out[row, 22:60] = (*tone, 255)
    laid(out, boards(38, 46, 8), 22, 44)
    out[43:46, [30, 31, 50, 51]] = (*IRON[1], 255)
    for x in (31, 50):
        roped(out, (x, 34), (x, 47))
    for left, seed in POSTS_AT:
        laid(out, pier(112, 13, seed), left - 2, 14)
    beam = bodied((76, 126), bezier((BEAM[0] + 1, 19), (40, 18), (BEAM[1] - 2, 19)), (7, 7), TIMBERS,
                  lambda step, across: 0.6 * np.sin(step * 0.8 + across * 3))
    laid(out, beam, 0, 0)
    out[15:23, [BEAM[0] - 2, BEAM[1] + 1]] = 0
    for x in (17, 62):
        for step in range(4):
            out[15:23, x + step] = (*ROPE[step % 2], 255)
    out = drum(out, 26, 57, 28)
    out = crank(out, 9, 32)

    return picture(ringed_ink(out, 62))


def ringed_ink(pixels, rows):
    """The ink line of the road's own things round all that stands over the road, down to row `rows`."""
    solid = pixels[..., 3] > 0
    ring = np.zeros_like(solid)
    for axis in (0, 1):
        for way in (1, -1):
            ring |= np.roll(solid, way, axis)
    ring &= ~solid
    ring[rows:] = ring[0] = False
    pixels[ring] = (*INK, 255)

    return pixels


def sluice_pieces():
    # under the road the recess's own picture shows the gate's lower half, in its shade
    top = gate()

    return {'fields-gate': top.crop((0, 0, top.width, 62)), 'fields-lintel': lintel(), 'fields-arch': arch()}
