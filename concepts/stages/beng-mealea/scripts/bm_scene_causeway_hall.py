"""Light and depth in the gate house on the terrace. The painting has it lit like open air: here its pillars stand in
the roof's shade at their heads and take the sun down their left sides, and behind them, through the openings, are
the beam and the pillars of its far side, cool and dim. The morning that comes in under the eave is a picture of
its own (`fx/moat-hall-light`), so it can breathe."""
import numpy as np
from PIL import Image

from bm_inks import STONE
from bm_kit_matter import noise, ramp
from bm_scene_causeway_shafts import PILLARS, SHAFT, WIDE, shafts

RAMP = np.asarray(STONE['moat'], float)
# the openings between them, and the row under the roof's beam
BAYS, LINTEL, FLOOR = ((36, 63), (80, 107), (124, 151)), 57, 101
# the far side of the hall, and how far to the right of the near pillars its own stand
FAR = ramp('#2f6a73', '#3f7d84', '#54929a', '#6fa8a6', '#8fbfb0')
BEHIND, SLIM = 8, 7
# how far the sun has come in under the roof on each pillar, as rows of shade
SHADE = 13


def step_of(colours):
    """Which step of the stone's ramp each colour is nearest to."""
    return ((colours[:, None].astype(float) - RAMP[None]) ** 2).sum(-1).argmin(1)


def relit(pixels):
    """Each pillar turned to the sun: three columns of it bright, the last third in shade, its head in the
    roof's own, whose edge falls aslant."""
    green = pixels[..., 1].astype(int) > np.maximum(pixels[..., 0], pixels[..., 2]).astype(int) + 18
    top, foot = SHAFT
    for left in PILLARS:
        for y in range(LINTEL, foot):
            for i in range(WIDE):
                spot = (y, left + i)
                if not pixels[spot][3] or green[spot]:
                    continue

                step = step_of(pixels[spot][None, :3])[0]
                under = LINTEL + SHADE - i * 0.7
                by = -2 if y < under - 4 else -1 if y < under else 0
                if y >= top:
                    by += 2 if i < 2 else 1 if i == 2 else -1 if i > 6 else 0
                    by -= i == WIDE - 1

                pixels[spot][:3] = RAMP[int(np.clip(step + by, 1, len(RAMP) - 2))]


def far_side(pixels):
    """The hall's other side, seen through its openings and only there."""
    back = np.zeros_like(pixels)
    grain = noise((pixels.shape[1], 64), (9, 3), 14)
    for left, right in BAYS:
        # its beam hangs lower than the near one, in the dark under the tiles
        for y in range(LINTEL - 1, LINTEL + 9):
            tone = 0 if y < LINTEL + 4 else 1
            back[y, left - 4:right + 5] = (*FAR[tone], 255)

        back[LINTEL + 5, left - 4:right + 5][grain[5, left - 4:right + 5] > 0] = (*FAR[2], 255)
        back[LINTEL + 8, left - 4:right + 5] = (*FAR[0], 255)
        pillar(back, left - 14 + BEHIND + 3, grain)

    bare = (pixels[..., 3] == 0) & (back[..., 3] > 0)
    bare[FLOOR:] = False
    pixels[bare] = back[bare]


def pillar(back, left, grain):
    for y in range(LINTEL + 9, FLOOR + 1):
        head, foot = y < LINTEL + 13, y > FLOOR - 5
        out = 1 if head or foot else 0
        for i in range(-out, SLIM + out):
            tone = 4 if i == -out else 3 if i < 3 else 2 if i < SLIM - 2 else 1
            worn = grain[y % 64, left + i] > 0.55
            joint = y in (LINTEL + 12, LINTEL + 24, FLOOR - 5)
            back[y, left + i] = (*FAR[max(0, tone - joint + (worn and tone < 4) - (y < LINTEL + 17))], 255)


def furnished(house):
    pixels = np.asarray(house).copy()
    relit(pixels)
    shafts(pixels)
    far_side(pixels)

    return Image.fromarray(pixels)


# the morning in the hall: where each beam comes in under the far beam, and where it lies on the paving, both as
# columns of the house; how wide it is there
BEAMS = ((34, 45, 13), (78, 89, 11), (122, 133, 12))
GLOW, CORE = np.array([34, 32, 18]), np.array([18, 16, 6])
LIGHT = (188, 52)


def hall_light(solid):
    """Slanting light in every opening, never over a pillar (`solid`, the house's own stones from the beam down),
    laid on as light. Its first row is the one under the roof's beam, its last lies on the paving."""
    out = np.zeros((LIGHT[1], LIGHT[0], 4), np.uint8)
    tall = FLOOR - LINTEL
    for start, end, wide in BEAMS:
        for y in range(8, LIGHT[1]):
            share = min(1, y / tall)
            left = start + (end - start) * share
            across = np.arange(LIGHT[0]) - left
            on, core = (across >= 0) & (across < wide), (across >= 2) & (across < wide * 0.55)
            if y < solid.shape[0] and y < tall:
                on &= ~solid[y]
                core &= ~solid[y]

            fade = 1 if y < tall + 4 else 0
            out[y, on, :3] = GLOW * fade
            out[y, core, :3] = (GLOW + CORE) * fade
            out[y, on, 3] = 255 if fade else 0

    return Image.fromarray(out)


MOTES = 4


def hall_motes(frame, solid):
    """Dust in the light: a few single specks that sink a pixel or two from frame to frame, none before a pillar."""
    random = np.random.default_rng(6)
    out = np.zeros((LIGHT[1], LIGHT[0], 4), np.uint8)
    for start, end, wide in BEAMS:
        for _ in range(4):
            y, along, beat = int(random.integers(12, FLOOR - LINTEL - 8)), random.uniform(0.1, 0.9), int(random.integers(MOTES))
            row = y + (frame + beat) % MOTES
            x = round(start + (end - start) * row / (FLOOR - LINTEL) + along * wide + np.sin(frame + beat))
            if (frame + beat) % MOTES < 3 and not solid[row, x]:
                out[row, x] = (255, 251, 224, 200 if (frame + beat) % MOTES == 1 else 130)

    return Image.fromarray(out)
