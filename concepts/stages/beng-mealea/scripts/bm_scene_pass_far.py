"""What the gallery's openings look out on, far to near: a garden court in the haze of the day, the
gallery across it, and the shaft the hoist goes up, its light turning to the evening's. One strip,
opaque, at 0.45 of the road's pace; and the zone's plate behind it all.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_far.py
"""
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter

from bm_art import save, snapped
from bm_kit_matter import noise, paint, ramp
from bm_scene_pass_parts import overscanned, spread, stones_of
from bm_scene_pass_rubble import rubble
from bm_scene_pass_court import AIR, court
from bm_scene_pass_stone import WEIGHTS, evened

WIDE, TALL = 950, 216
# the day out there from the shade under its trees to the open air: jade to blue-white
DAY = ramp('#4f8286', '#6a9d9c', '#87b6ae', '#a5cbbf', '#c3dccd', '#ddebdc', '#f1f7ea')
# a room behind the wall: little light in it, and all of it blue; so far off its darks are the air's, or it would stand as
# near as the walk before it
ROOM = ramp('#314d60', '#38566a', '#416276', '#4d7187', '#628799', '#80a5b0')
# the shaft's, from the last daylight at its top to the dark at its foot
EVENING = ramp('#25455c', '#2f5a72', '#3f738a', '#578fa1', '#79adb5', '#a3ccca', '#cbe4da')
GARDEN, ACROSS, COURT, SHAFT = (0, 285), (285, 578), (578, 735), (735, WIDE)
# down to which row the court's leaves reach, and how much lighter than the leaves the day in a gap of them may be
LEAVES, GAP = 56, 0.3
THRESHOLD = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32


def toned(share, colours, meets=0.16):
    """A share of light onto a ramp, its steps met in a narrow dither."""
    height, width = share.shape
    steps = share * (len(colours) - 1)
    whole = np.floor(steps)
    part = np.clip((steps - whole - 0.5) / meets + 0.5, 0, 1)
    grid = np.tile(THRESHOLD, (height // 4 + 1, width // 4 + 1))[:height, :width]

    return paint(np.clip(whole + (part > grid), 0, len(colours) - 1), colours)


def light_of(name, width, rows):
    rgb = np.asarray(snapped(name, width=width, keyed=False).convert('RGB')).astype(float)[rows[0]:rows[1]]
    light = rgb @ WEIGHTS / 255

    return evened(light, light > 0.02, (70, 90))


def garden(width, seed=0):
    """The pale trunks of the court through the haze: near the ground nearly nothing but light."""
    # no trunk out there is ruled: each row lies a little aside from the one over it
    aside = np.round(noise((8, TALL), (8, 26), 17)[:, :1] * 3 + noise((8, TALL), (8, 7), 18)[:, :1] * 1.2).astype(int)
    columns = np.clip(np.arange(width)[None] + seed + aside, 0, 503)
    light = np.take_along_axis(light_of('field-back', 504, (0, TALL)), columns, 1)
    # a gap in the leaves is no brighter than the air round it, or it hangs up there as a splat
    light[:LEAVES] = np.minimum(light[:LEAVES], uniform_filter(light, 21)[:LEAVES] + GAP)
    down = np.linspace(0, 1, TALL)[:, None]
    share = 0.5 + (light - 1) * (0.34 - 0.18 * down) + 0.26 * down
    # and the day comes down through its leaves in slanted bars, each thinning out to both its sides, over trunks and
    # air alike: they are the edges the eye finds out there, and no trunk's is
    y, x = np.mgrid[0:TALL, 0:width]
    bars = noise((width + TALL, 1), (23, 1), 19)[0][x + TALL - 1 - (y * 0.5).astype(int)]
    share += 0.2 * np.clip(0.5 + bars * 1.3, 0, 1) * np.clip(0.3 + down * 1.4, 0, 1) - 0.08

    return toned(np.clip(share + noise((width, TALL), (40, 14), 3) * 0.05, 0, 1), DAY, 0.6)


# the far gallery's bays: (its middle, what is in it), its openings' top row and foot
FAR_BAYS, OPEN_ROWS = ((26, 'window'), (78, 'plain'), (128, 'door'), (180, 'window'), (232, 'plain'), (276, 'window')), (76, 138)
FAR_FOOT = 166


def across(width):
    """The gallery on the far side of the court, seen from the dark: its own wall hardly lit, the balusters of
    its windows a tone paler than it and the court a dim aqua between them."""
    y, x = np.mgrid[0:TALL, 0:width].astype(float)
    masonry = np.nan_to_num(spread(stones_of('pass', base=0.36, bite=0.5), width, TALL, 90, 20).light, nan=0.2)
    tones = 0.4 + 3.2 * masonry - 1.0 * np.clip((60 - y) / 50, 0, 1)
    # its floor, in the light of its windows
    floor = y >= FAR_FOOT
    tones[floor] = (2.6 - (y - FAR_FOOT) * 0.045 + 0.7 * noise((width, TALL), (26, 3), 8))[floor]
    tones[FAR_FOOT - 3:FAR_FOOT] = 3.2
    for row, tone in ((58, 3.4), (59, 2.6), (64, 0.8), (65, 3.0)):
        tones[row] = tone

    out = paint(np.clip(tones, 0, len(ROOM) - 1), ROOM)
    for middle, kind in FAR_BAYS:
        pier(out, middle + 24)
        if kind != 'plain':
            opening(out, middle, kind)

    return out


def pier(out, middle):
    """A flat pillar of the wall, lit on its left."""
    for x, tone in zip(range(middle - 5, middle + 5), (1, 4, 3, 3, 3, 3, 3, 2, 2, 0)):
        if 0 <= x < out.shape[1]:
            out[62:FAR_FOOT, x, :3] = ROOM[tone]

    left, right = max(0, middle - 7), min(out.shape[1], middle + 7)
    for row, tone in ((66, 4), (67, 3), (70, 1), (156, 4), (157, 3), (161, 1)):
        out[row, left:right, :3] = ROOM[tone]


def opening(out, middle, kind, half=13):
    """A window or a door with its frame round it: what is seen through it, then its balusters."""
    top, sill = OPEN_ROWS
    foot = sill if kind == 'window' else FAR_FOOT
    left, right = max(0, middle - half), min(out.shape[1], middle + half)
    out[top - 5:min(foot + 5, FAR_FOOT), max(0, left - 5):right + 5, :3] = ROOM[3]
    out[top - 5, max(0, left - 5):right + 5, :3] = ROOM[4]
    out[top - 1:foot, max(0, left - 1):right + 1, :3] = ROOM[0]
    seen = court(right - left, foot - top, seed=middle, foot=None if kind == 'window' else (0.6, 0.97), tree=0.3)
    out[top:foot, left:right, :3] = (AIR * (0.74, 0.8, 0.9)).round()[np.clip((seen - 1.4).round().astype(int), 0, 4)]
    if kind != 'window':
        return

    for bar in range(left + 1, right - 2, 6):
        for row in range(top, sill):
            ring = (row - top) % 15 in (0, 1, 7)
            wide = slice(bar - 1, bar + 5) if ring else slice(bar, bar + 4)
            out[row, wide, :3] = ROOM[4]
            out[row, wide.stop - 1, :3] = ROOM[2]
            out[row, wide.start, :3] = ROOM[5]

    out[sill:sill + 2, max(0, left - 4):right + 4, :3] = ROOM[5]


def evening(width):
    """Up through the heap: pale at the top, blue below, the great blocks standing in at both its sides."""
    y, x = np.mgrid[0:TALL, 0:width].astype(float)
    middle = width * 0.5 + (y - 100) * 0.1
    beam = np.clip(1.25 - np.abs(x - middle) / (width * 0.4), 0, 1) ** 0.7
    share = 0.34 + 0.6 * beam * (1 - 0.7 * y / TALL)
    out = toned(np.clip(share + noise((width, TALL), (60, 40), 21) * 0.06, 0, 1), EVENING)

    blocks = rubble(width, TALL, 6, where=np.abs(x - middle) > width * 0.24 + y * 0.03)
    sides = ~np.isnan(blocks.light)
    stone = toned(np.clip(np.nan_to_num(blocks.light) * 0.85 - 0.02 + 0.16 * (1 - y / TALL), 0, 1), EVENING)

    return np.where(sides[..., None], stone, out)


def strip():
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    for (left, right), part in ((GARDEN, lambda wide: garden(wide, 124)), (ACROSS, across), (COURT, lambda wide: garden(wide, 300)), (SHAFT, evening)):
        out[:, left:right] = part(right - left)

    return Image.fromarray(out)


def sky():
    """The zone's plate. The strip hides it but for a row or two when the screen shakes: dark, or that shows
    as a pale line over the vault."""
    return Image.fromarray(toned(np.clip(0.14 + noise((504, TALL), (80, 16), 4) * 0.12, 0, 1), EVENING))


if __name__ == '__main__':
    print(save(overscanned(strip()), 'backdrops/beng-mealea/pass-far.png', most=48))
    print(save(sky(), 'backdrops/beng-mealea/pass-sky.png'))
