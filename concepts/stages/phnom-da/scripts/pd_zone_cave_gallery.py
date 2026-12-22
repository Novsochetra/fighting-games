"""What the window in the Cave's far wall looks out on, `cave-gallery` 0.15: the hill's next hall, all pale
air and flat shapes, its columns standing in the same water, and on a sheet of its own what moves there
(`cave-gallery-live`): a second fall, its foam, and one raiders' boat with a lamp, far out."""
import numpy as np

from pd_hill_kit import fewer_colours, picture_of
from pd_kit_matter import noise, paint, ramp
from pd_zone_cave_rock import line

WIDTH, HEIGHT = 560, 216
AIR = ramp('#26344f', '#304764', '#3f5d7a', '#53768f', '#6d91a2', '#8cacb4', '#adc5c4', '#cbd9d2')
LAMP = ramp('#8a5a34', '#d98f45', '#ffd589')
# the far lake's line, and where the day comes down on it: its middle and half its width
LAKE, DAY = 158, (322, 62)
# columns as (middle, half its width at the waist, its head's row, how near): the near ones darker
COLUMNS = [(203, 4.2, 96, 1), (216, 2.0, 96, 0), (232, 2.2, 92, 0), (248, 3.4, 90, 1), (281, 2.2, 84, 0), (292, 3.6, 80, 1), (341, 1.8, 80, 0), (352, 3.8, 82, 2), (374, 2.0, 94, 0), (392, 3.6, 90, 1)]
# the far roof's underside, by column
ROOF = [(0, 104), (196, 102), (224, 110), (250, 104), (280, 101), (304, 97), (322, 94), (340, 98), (362, 106), (392, 104), (560, 102)]
# the moving part: its left edge, its top, how wide and tall
LIVE = (296, 40, 56, 132)
FRAMES = 8


def air():
    """Light that grows toward the day's fall and toward the water."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    day = np.clip(1 - np.abs(x - DAY[0] - (y - 90) * 0.16) / DAY[1], 0, 1)

    return 1.5 + day * 1.8 + np.clip((y - 100) / 54, 0, 1) * 1.6 + noise((WIDTH, HEIGHT), (46, 22), 401) * 0.3


def roofed(tones):
    """The roof over there: a flat dark shape with long teeth."""
    rough = noise((WIDTH, 8), (9, 8), 403)[0] * 3 + noise((WIDTH, 8), (4, 8), 404)[0] * 2
    foot = line(WIDTH, ROOF) + rough
    random = np.random.default_rng(405)
    for middle in np.cumsum(random.integers(7, 19, 48)):
        long, half = random.integers(6, 26), random.uniform(1.5, 3.2)
        for column in range(max(int(middle - half), 0), min(int(middle + half) + 1, WIDTH)):
            foot[column] += long * (1 - abs(column + 0.5 - middle) / (half + 0.6))
    y = np.arange(HEIGHT)[:, None]

    return np.where(y < np.round(foot)[None], 0.55 + (y > foot[None] - 2) * -0.4 + noise((WIDTH, HEIGHT), (13, 7), 406) * 0.6, tones)


def columned(tones):
    """Each column wide at its head and its foot, waisted, two flat tones: lit where it turns to the day."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    for middle, half, head, near in COLUMNS:
        share = np.clip((y - head) / (LAKE - head), 0, 1)
        wide = half * (1 + 2.2 * (1 - share) ** 9 + 2.0 * share ** 9 + 0.14 * np.sin(y * 0.8 + middle))
        across = (x - middle - np.sin(y / 17 + middle) * 0.8) / wide
        body = 1.5 - near * 0.55
        turned = np.where(across * np.sign(DAY[0] - middle) > 0.35, body + 0.9, body)
        tones = np.where((np.abs(across) < 1) & (y >= head) & (y < LAKE), turned, tones)

    return tones


def lake(tones):
    """The water: what stands over it turned over in it, a pale line where it begins."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    under = np.clip(2 * LAKE - y - 1, 0, HEIGHT - 1)
    slid = np.clip(x + np.round(noise((WIDTH, HEIGHT), (26, 2), 408) * 3).astype(int), 0, WIDTH - 1)
    deep = np.clip((y - LAKE) / 40, 0, 1)
    out = np.where(y >= LAKE, tones[under, slid] - 0.5 - deep * 0.5, tones)

    return np.where(y == LAKE, out + 0.8, out)


def gallery():
    tones = lake(columned(roofed(air())))

    return fewer_colours(picture_of(paint(np.clip(tones, 0, 6.6), AIR).astype(float)), 24)


def boat(pixels, frame):
    """A long low hull, a man's height of pole with a lamp on it, and the lamp's broken light."""
    left, row = 4, LAKE - LIVE[1] + 3
    for x, y in [(i, 0) for i in range(1, 12)] + [(0, -1), (12, -1)] + [(i, 1) for i in range(3, 10)] + [(3, -up) for up in range(1, 6)]:
        pixels[row + y, left + x] = (*AIR[0], 255)
    flare = frame in (2, 5, 6)
    pixels[row - 6, left + 3] = (*LAMP[2], 255)
    for x, y in ((2, -6), (4, -6), (3, -7), (3, -5)):
        pixels[row + y, left + x] = (*LAMP[1 if flare or y == -7 else 0], 235)
    for step, (y, half) in enumerate(((3, 2), (5, 1), (7, 2), (10, 1))):
        shift = (frame + step * 3) % 4 // 2 - (step % 2)
        for x in range(-half, half + 1):
            pixels[row + y, left + 3 + x + shift] = (*LAMP[1 if step < 2 else 0], 215 - step * 34)

    return pixels


def fall(pixels, frame):
    """A thread of the storm off that roof, two strands that slide down and break, foam at its foot."""
    foot = LAKE - LIVE[1]
    grain = noise((16, 48), (2, 7), 411)
    for y in range(60, foot):
        spread = 1 + (y / foot) ** 2 * 2.2
        for x in range(int(27 - spread), int(28 + spread) + 1):
            if grain[(y - frame * 6) % 48, x % 16] > -0.1 - 0.5 * (abs(x - 27.5) < 1):
                pixels[y, x] = (*AIR[7 if abs(x - 27.5) < 1 else 6], 225)
    foam = np.random.default_rng(420 + frame)
    for x in range(20, 36):
        tall = max(0, 3 - abs(x - 27.5) * 0.4) + foam.uniform(-0.6, 0.9)
        for up in range(int(round(tall))):
            pixels[foot - up, x] = (*AIR[7 - (up > 1)], 240)
    for ring in range(2):
        half = 9 + (frame + ring * 4) % FRAMES * 1.6
        for side in (-1, 1):
            pixels[foot + 2 + ring * 2, int(27.5 + side * half) - 1:int(27.5 + side * half) + 2] = (*AIR[6], 190)

    return pixels


def live():
    """Its frames side by side, as a layer's `flow` wants them."""
    frames = [boat(fall(np.zeros((LIVE[3], LIVE[2], 4)), frame), frame) for frame in range(FRAMES)]

    return picture_of(np.hstack(frames))


def shine():
    """The day lying on that water in level dashes, on the layer the moving part goes with."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    near = np.clip(1 - np.abs(x - DAY[0]) / 60, 0, 1)
    dash = (noise((WIDTH, HEIGHT), (13, 2), 409) > 0.48 - 0.24 * near) & (y % 3 == 0) & (y > LAKE)

    return picture_of(paint(np.where(dash, 4.2 + near * 1.4, np.nan), AIR).astype(float))
