"""What the moat makes of the raiders' dugouts, over its own near water: each hull upside down in it, its honey or its
grey and its red band broken by the ripples, and what it throws while it goes: a curl at its bow and a short wake that
goes dull (`mirror` in src/data/boats.js, src/render/scene/boat-mirrors.js). Frames side by side.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing_mirror.py
"""
import numpy as np
from PIL import Image

from bm_art import GAME, onto, palette_of, save
from bm_kit_matter import noise
from bm_scene_crossing_parts import WATERS, parts_of, picture
from bm_scene_crossing_sparkle import beside, drawn
from bm_scene_crossing_wet import wake
from bm_sets_dugout import FREE, RIM

FRAMES, DEEP, SIDE = 4, 12, 4
# the hull's row the water stands on, and how many of its rows go into one of the water's
LINE, SQUEEZE = RIM + FREE - 1, 1.55
# (row, from, to, how light) of the water its stem turns over, to the right, frame by frame
CURL = (
    ((3, 0, 6, 7), (4, 4, 11, 6), (5, 9, 15, 5), (5, 0, 5, 1), (6, 13, 18, 4)),
    ((2, 0, 4, 7), (3, 2, 8, 7), (4, 7, 13, 6), (4, 0, 4, 1), (5, 11, 17, 5), (6, 15, 20, 4)),
    ((1, 1, 4, 7), (2, 0, 6, 7), (3, 5, 10, 6), (3, 0, 3, 1), (4, 9, 15, 6), (5, 14, 19, 5)),
    ((2, 1, 3, 6), (3, 0, 5, 7), (4, 3, 10, 7), (5, 0, 5, 1), (5, 10, 17, 5), (6, 16, 21, 4)),
)


def mirrored(boat, frame, seed):
    """Row by row down from the waterline: slipped to a side, more and more of it gone, fainter."""
    rgb, solid = parts_of(boat)
    wide = boat.width + SIDE * 2
    out, seen = np.zeros((DEEP, wide, 3)), np.zeros((DEEP, wide), bool)
    torn = noise((wide, 32), (13, 1.5), seed) * 0.5 + 0.5
    for row in range(1, DEEP):
        source = LINE - 1 - round((row - 1) * SQUEEZE)
        slip = SIDE + round(np.sin(row * 1.25 + frame * np.pi / 2) * min(2, 0.5 + row / 4))
        share = np.interp(row, (1, DEEP), (0.66, 0.36))
        whole = solid[source] & (torn[row + 8, slip:slip + boat.width] > 0.1 + row / DEEP * 0.42)
        spots = np.flatnonzero(whole) + slip
        out[row, spots] = rgb[source][whole] * share + WATERS[2] * (1 - share)
        seen[row, spots] = True

    return out, seen


def lapped(out, seen, boat, frame, seed):
    """The line where it meets the water: strokes of light that slip along it, dark under some of them, none level with
    the next, the hull's own foot between them."""
    random = np.random.default_rng(seed)
    foot = np.flatnonzero(np.asarray(boat)[LINE - 1, :, 3]) + SIDE
    x = foot.min() - 3 - frame
    while x < foot.max() + 3:
        long, up = int(random.integers(3, 10)), int(random.uniform() < 0.4)
        spot = slice(max(0, x), min(foot.max() + 4, x + long))
        out[1 - up, spot], seen[1 - up, spot] = WATERS[7 if random.uniform() < 0.6 else 6], True
        if random.uniform() < 0.7:
            under = slice(max(0, x + 2), min(foot.max() + 2, x + long + 3))
            out[2 - up, under], seen[2 - up, under] = WATERS[1], True

        x += long + int(random.integers(3, 8))


def mirror(name, seed):
    boat = Image.open(GAME / f'sprites/boats/{name}.png').convert('RGBA')
    frames = []
    for frame in range(FRAMES):
        out, seen = mirrored(boat, frame, seed)
        lapped(out, seen, boat, frame, seed)
        frames.append(picture(out, seen))

    return beside(frames)


def bow():
    return beside([drawn((22, 8), [(row, first, last, WATERS[tone]) for row, first, last, tone in marks]) for marks in CURL])


def trail():
    return beside([wake(frame, 72).crop((0, 4, 72, 16)) for frame in range(3)])


if __name__ == '__main__':
    SHEETS = {'dugout-mirror': lambda: mirror('bm-dugout', 5), 'dugout-old-mirror': lambda: mirror('bm-dugout-old', 9),
              'dugout-bow': bow, 'dugout-wake': trail}
    for name, make in SHEETS.items():
        sheet = make()
        sheet = onto(sheet, palette_of([sheet], 20))
        print(save(sheet, f'sprites/boats/bm-{name}.png', 24).stem, sheet.size)
