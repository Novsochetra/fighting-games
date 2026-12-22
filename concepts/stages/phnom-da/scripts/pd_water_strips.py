"""The strips of the flood, seen flat from the side, 512 wide and tiling sideways. The engine lays
them over each other and slides each at its own pace (`src/render/scene/flood/flood-sheets.js`):

    body     the water itself, from the wet edge at its back to the deep: level tongues of six tones
    plume    silt carried along in clouds a tone lighter or darker, under what the water mirrors
    silk     lines of current that swell, run together and part (pd_water_currents.py)
    glints   sparks of light, in patches (pd_water_currents.py too)
    things   straw and leaves, each in its own dent of the water
    crest    what the back edge is in place of a ruled line: low swells, lit in short runs
    wavelet  small waves that run along that edge
    froth    foam where the water stands against a wall, in broken runs
    back     the far water, paled
"""
import numpy as np

from pd_fx_tools import long_runs, wavy

WIDTH = 512
# the line is each strip's row 0, but for those that stand over it
OVER = 3
CLEAR = [1, 1, 0.62, 0.66, 0.72, 0.78, 0.84, 0.9, 0.94, 0.97]


def clear(rows):
    return np.zeros((rows, WIDTH, 4))


def tidy(index, shortest):
    """Tongues, never specks: a level run too short takes the tone of the row over it."""
    out = index.copy()
    for tone in np.unique(index):
        short = (out == tone) & ~long_runs(out == tone, shortest)
        out[short] = np.roll(out, 1, axis=0)[short]

    return out


def tones_at(rows, seed, steps):
    """The tone of every pixel: `steps` are (row, tone), eased between, their edges drawn out into
    long level tongues, the longer the deeper."""
    down = np.arange(rows)[:, None]
    reach = 0.8 + down * 0.13
    tongues = wavy((rows, WIDTH), 120, 2.2, seed) + 0.5 * wavy((rows, WIDTH), 46, 1.4, seed + 1)
    at = np.interp(down + tongues * reach, *zip(*steps))

    return tidy(np.round(at).astype(int), 7)


DEPTHS = [(0, 6), (1.5, 6), (4, 5), (10, 4), (18, 3), (29, 2), (46, 1), (70, 0)]


def tone_at(look, down):
    """The tone the body has `down` rows under its line."""
    rows, tones = zip(*DEPTHS)

    return np.clip(np.interp(np.asarray(down) * look['steep'], rows, tones).round(), 0, 6).astype(int)


def painted(colours, index):
    return np.dstack([np.array(colours, float)[index], np.full(index.shape, 255.0)])


def body(look, rows=104):
    steps = [(row / look['steep'], tone) for row, tone in DEPTHS]
    out = painted(look['ramp'], np.clip(tones_at(rows, 301, steps), 0, 6))
    out[: len(CLEAR), :, 3] = np.array(CLEAR)[:, None] * 255

    return out


def strokes(shape, seed, bars, shortest=5):
    """Level strokes, as a number for each pixel: how many of `bars` the noise there is over."""
    lie = wavy(shape, 40, 0.7, seed) + 0.4 * wavy(shape, 90, 3, seed + 1)

    return sum(long_runs(lie > bar, shortest).astype(int) for bar in bars)


def behind(look, rows=16):
    """The water behind what stands in it: a tone lighter, in strokes of its own."""
    index = np.clip(tones_at(rows, 311, [(0, 6), (6, 6), (12, 5), (16, 5)]), 0, 6)
    index = np.clip(index - strokes((rows, WIDTH), 313, (0.55, 1.15)), 0, 6)
    out = painted(look['ramp'], index)
    lit = strokes((rows, WIDTH), 316, (0.75, 1.25))
    for step in (1, 2):
        out[lit == step, :3] = look['light'][step]

    return out


def plume(look, rows=64):
    out = clear(rows)
    down = np.arange(rows)[:, None]
    base = tone_at(look, down)
    cloud = wavy((rows, WIDTH), 88, 5, 321) + 0.35 * wavy((rows, WIDTH), 30, 1.6, 322)
    ramp = np.array(look['ramp'], float)
    for lie, step in ((cloud > 0.62, 1), (cloud < -0.78, -1)):
        lie = long_runs(lie & (down > 2), 9)
        tone = np.clip(base + step, 0, 6) * np.ones((1, WIDTH), int)
        out[lie] = np.dstack([ramp[tone], np.full(tone.shape, 255.0)])[lie]

    if look['sheen']:
        lay_sheen(out, look, down)

    return out


def lay_sheen(out, look, down):
    """Where the bright of the sky lies: broad patches of level strokes, closed at their hearts."""
    lie = wavy(out.shape[:2], 150, 9, 325) + 0.55 * wavy(out.shape[:2], 48, 0.9, 326)
    bar = 1.25 - look['sheen'] + np.interp(down, [0, 2, 8, 24, 40], [2, 0.2, 0, 0.35, 2])
    for step in (0, 1):
        out[long_runs(lie > bar + 0.42 * step, 6)] = (*look['light'][step], 255)


def things(look, rows=34):
    """A few straws and leaves: a lit top, a shaded side, and the dent of darker water each lies in."""
    out = clear(rows)
    dark = look['ramp'][2]
    rng = np.random.default_rng(383)
    for i, (tones, long) in enumerate(look['things']):
        x = int((i + rng.uniform(0.15, 0.75)) * WIDTH / len(look['things']))
        y = int(rng.integers(4, rows - 4))
        for step in range(-2, long + 2):
            out[y + 1, (x + step) % WIDTH] = (*dark, 255)

        for step in range(long):
            rise = 1 if step in (0, long - 1) and long < 6 else 0
            tone = tones[0 if step % 5 else 1]
            out[y - (1 if long > 8 and step < 3 else 0) + rise * 0, (x + step) % WIDTH] = (*tone, 255)
            if long < 6 and 0 < step < long - 1:
                out[y - 1, (x + step) % WIDTH] = (*tones[1], 255)

    return out
