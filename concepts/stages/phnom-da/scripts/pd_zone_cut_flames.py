"""The Laterite Cut's open flames in the storm: tongues that rise, lean right before the wind, tear off and
start again, six frames round, no two alike; and the rim of warm light on whatever stands near one."""
import numpy as np

from pd_hill_kit import picture_of, rgba

FRAMES = 6
RED, RUST, AMBER, GOLD, CREAM = (170, 42, 20), (222, 82, 24), (246, 146, 36), (255, 204, 90), (255, 244, 196)
HEAT = [RED, RUST, AMBER, GOLD, CREAM]
# how high a tongue stands in each frame, as a share of its full height, and how far the gust lays it over
RISES = (0.72, 0.9, 1.0, 0.82, 0.6, 0.94)
LAID = (0.5, 0.8, 1.15, 1.35, 1.0, 0.65)


def tongue(heat, root, size, frame, lean=1.0):
    """One tongue onto a field of heat: `root` is its foot `(x, row)`, `size` its half width and height."""
    (x, foot), (half, tall) = root, size
    high = tall * RISES[frame]
    rows, columns = heat.shape
    for up in range(round(high) + 1):
        row = foot - up
        if not 0 <= row < rows:
            continue

        share = min(up / max(high, 1), 1)
        curl = np.sin(frame / FRAMES * 2 * np.pi - share * 3.6) * share * half * 0.5
        middle = x + lean * LAID[frame] * share**1.5 * tall * 0.42 + curl
        wide = half * (1 - share) ** 0.75 * (0.78 + 0.5 * np.sin(np.pi * min(share * 1.7, 1)))
        for column in range(max(int(middle - wide), 0), min(int(middle + wide) + 2, columns)):
            side = abs(column - middle) / max(wide, 0.5)
            if side <= 1.02:
                heat[row, column] = max(heat[row, column], (1.12 - side * 0.72) * (1 - share * 0.62))

    return heat


def torn_off(heat, root, size, frame):
    """What the gust tears off a tongue's tip, a pixel or two, gone by the frame after."""
    (x, foot), (half, tall) = root, size
    if frame in (3, 4):
        away = frame - 2
        row, column = round(foot - tall * 0.92 - away), round(x + tall * 0.55 + away * 2.4)
        if 0 <= row < heat.shape[0] and 0 <= column < heat.shape[1] - 1:
            heat[row, column:column + 3 - away] = 0.3

    return heat


def alight(heat):
    """The field in the fire's five tones."""
    steps = np.digitize(heat, (0.12, 0.34, 0.54, 0.72, 0.9)) - 1
    pixels = np.dstack([np.array(HEAT, float)[np.clip(steps, 0, 4)], (steps >= 0) * 255.0])

    return pixels


def fire(size, tongues, frame):
    """A fire on a canvas `(wide, tall)`: each tongue `(x, row, half, height, beat)` on a beat of its own."""
    wide, tall = size
    heat = np.zeros((tall, wide))
    for x, row, half, high, beat in tongues:
        now = (frame + beat) % FRAMES
        heat = torn_off(tongue(heat, (x, row), (half, high), now), (x, row), (half, high), now)

    return alight(heat)


def laid(pixels, top):
    """`top` over `pixels` where it is solid."""
    out = pixels.copy()
    solid = top[..., 3] > 0
    out[solid] = top[solid]

    return out


def candle(frame):
    """`cut-flame`: the yard's candle, its wick in the middle of the last row."""
    pixels = fire((15, 14), [(7, 12, 2.3, 10.5, 0)], frame)
    pixels[13, 7] = (74, 60, 58, 255)

    return picture_of(pixels)


def facing(pixels, flame, reach, deep=2, notch=0.55):
    """How much of its light each pixel of a thing takes from a flame at `(x, row)` of its picture: the first
    `deep` in from an edge turned to it, the nearer the more. An edge is where the thing ends, or a line
    within it darker by `notch`."""
    rows, columns = pixels.shape[:2]
    light = pixels[..., :3].max(-1)
    solid = pixels[..., 3] > 200
    share = np.zeros((rows, columns))
    for row, x in zip(*np.nonzero(solid & (light > 46))):
        away = np.hypot(x - flame[0], (row - flame[1]) * 1.15)
        toward = 1 if flame[0] > x else -1
        for step in range(1, deep + 1):
            beside = x + toward * step
            closed = 0 <= beside < columns and solid[row, beside] and light[row, beside] > light[row, x] * notch
            if away <= reach and not closed:
                share[row, x] = (1 - away / reach) ** 0.7 / step
                break

    return share


def warm_rim(picture, flame, reach, glow=(255, 150, 62), strength=0.9):
    """A thing with the rim a flame near it lays on its near sides."""
    pixels = rgba(picture)
    share = facing(pixels, flame, reach)[..., None] * strength
    pixels[..., :3] += (np.array(glow, float) - pixels[..., :3]) * share

    return picture_of(pixels)


def flames():
    return {f'cut-flame-{frame}': candle(frame) for frame in range(FRAMES)}
