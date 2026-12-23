"""The rain that stood in the last gallery goes down with him: it pours over both ends of the broken floor,
finds the old drain under the buried hall, and falls out of that into the next gallery, where it lies."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_scene_fall_light import FLOOR, GALLERY, LEFT, NEXT, TOP, blank, strength
from bm_scene_fall_drain import MOUTH, STREAM
from bm_scene_fall_lotus import FRAME, LOTUS
from bm_scene_roofs_courses import COLD, EVENINGS
from bm_scene_roofs_flood import FLOOD
from bm_scene_roofs_last import WATER as STANDS

# the head of the lotus' frame, which the lesser fall breaks on, and the two threads that go on from there: [column,
# the row each starts on, the one it ends on]
LEDGE = LOTUS[1] - FRAME
THREADS = ((LOTUS[0] - FRAME - 1, LEDGE, FLOOR - 2), (47, LEDGE + 1, LOTUS[1] + FRAME + 22))
# [the ribbon's middle as it leaves its edge, how wide, the row it starts on, the one its last drops reach]
POURS = ((-51, 7, GALLERY, FLOOR), (54, 4, GALLERY, LEDGE + 3))
# where the water of the last gallery is cut off by the hole, and how far it runs from there to its edge:
# [its column, the way it runs, how far, how deep it is as it leaves]
TONGUES = ((-65, 1, 18, 9), (64, -1, 12, 6))
SPILLS = ((MOUTH - 2, 5, STREAM, NEXT + 74),)
BEATS, RUN = 4, 64


def ribbon(out, light, beat, water, number):
    """Water that falls: whole as it leaves its edge, torn into strings further down and into drops at
    last, gold as long as a ray is on it. Its streaks are long, and all go down at one speed."""
    middle, wide, first, last = water
    across = wide + 6
    streaks, torn = (noise((across * 3, RUN), (1.3, long), 80 + number + long)[:, :across] for long in (17, 11))
    for row in range(first, last):
        down = (row - first) / max(1, last - first)
        spread = (wide + down * 5) / 2
        place = (row - beat * RUN // BEATS) % RUN
        for strand in range(across):
            aside = strand - (across - 1) / 2
            # its head is round: it comes over an edge, it does not start in the air
            if row - first < aside * aside * 0.45:
                continue

            if abs(aside) > spread + torn[place, strand] * 1.2 or torn[place, strand] < down * 1.25 - 1.02:
                continue

            step = 5 + (streaks[place, strand] > -0.1) + (streaks[place, strand] > 0.42) - (aside > spread * 0.55)
            column = middle + strand - across // 2
            ray = light[row - TOP, column - LEFT] if row - TOP < light.shape[0] else 0
            out[row - TOP, column - LEFT] = (*EVENINGS[ray, step], 255)


def tongue(out, light, beat, spot, number):
    """The still water as it finds the end of its floor: it runs out level, bends over the stones as one body of
    water, its bands all turning down with it, and goes white where the fall takes it."""
    cut, way, far, deep = spot
    streaks = noise((RUN, 24), (9, 2), 60 + number)
    ragged = noise((far, 1), (3, 1), 70 + number)[0]
    for along in range(far):
        bent = along / (far - 1)
        head = STANDS + int(round(bent ** 2.4 * 14))
        body = max(3, int(round(deep + bent ** 1.3 * 24 + ragged[along] * 3 * bent)))
        for down in range(body):
            band = streaks[int(down / body * 23), (along + down - beat * RUN // BEATS) % RUN]
            falls = np.clip((head + down - STANDS - 13) / 10, 0, 1) * (bent > 0.3)
            step = 3 + bent * 1.6 + (band > 0.1) + (band > 0.5) - down / body * 1.6 + (down == 0) * 2.4 + falls * 3
            column, row = cut + way * along - LEFT, head + down - TOP
            tone = int(np.clip(round(step), 1, 7))
            ray = light[row, column]
            out[row, column] = (*(FLOOD[tone] if falls < 0.45 and not (ray and down == 0 and bent > 0.5) else EVENINGS[ray, tone]), 255)


def soaked(rgb, own):
    """The stones on both sides of what falls are dark with it, less the farther down."""
    y, x = np.mgrid[TOP:TOP + rgb.shape[0], LEFT:LEFT + rgb.shape[1]]
    ragged = noise((rgb.shape[1], rgb.shape[0]), (3, 14), 41) * 4
    for middle, wide, first, _ in (*POURS, *SPILLS):
        down = y - first
        wet = own & (down >= -2) & (down < 46) & (np.abs(x - middle) < wide / 2 + 6 + ragged - down * 0.08)
        rgb[wet] = rgb[wet] * 0.74 + FLOOD[0] * 0.12


def splash(out, light, beat, middle, row):
    random = np.random.default_rng(7 + beat)
    for _ in range(9):
        across, up = int(random.integers(-8, 9)), int(random.integers(0, 6))
        if abs(across) > up - 1:
            out[row - up - TOP, middle + across - LEFT] = (*COLD[7 - up // 3], 255)

    out[row - TOP, middle - 6 - LEFT:middle + 7 - LEFT] = (*COLD[6], 255)


def thread(out, light, beat, spot):
    """A thread of it that keeps to the stone: beads that run down one after the other, thinner to its end."""
    column, first, last = spot
    for row in range(first, last):
        run = (row - beat * 4) % 16
        if run < 11 - 6 * (row - first) / (last - first):
            aside = column + (row // 19 % 2)
            out[row - TOP, aside - LEFT] = (*EVENINGS[light[row - TOP, aside - LEFT], 7 if run < 2 else 6 if run < 5 else 5], 255)


def falling(ribbons, splashes=(), tongues=(), threads=()):
    """The ribbons on each beat, cut to what is painted, with the place of the cut in the fall."""
    light, frames = strength(), []
    for beat in range(BEATS):
        out = blank()
        for number, each in enumerate(ribbons):
            ribbon(out, light, beat, each, number)

        for number, spot in enumerate(tongues):
            tongue(out, light, beat, spot, number)

        for spot in threads:
            thread(out, light, beat, spot)

        for middle, row in splashes:
            splash(out, light, beat, middle, row)

        frames.append(Image.fromarray(out))

    boxes = [frame.getbbox() for frame in frames]
    cut = (min(box[0] for box in boxes), min(box[1] for box in boxes), max(box[2] for box in boxes), max(box[3] for box in boxes))
    print('water lies at', cut[0] + LEFT, cut[1] + TOP)

    return [frame.crop(cut) for frame in frames]


def pour():
    return falling(POURS, ((-52, FLOOR - 1), (54, LEDGE)), TONGUES, THREADS)


def spill():
    return falling(SPILLS)
