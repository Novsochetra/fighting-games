"""The lines of current on the flood (see pd_water_strips.py): each swells, runs into the next, parts
from it and shows only in runs, with its fold under it; the foam that is laced between them; and the sparks
of light that drift over it all."""
import numpy as np

from pd_fx_tools import long_runs, wavy
from pd_water_strips import WIDTH, clear, tone_at


def thread(rng, rows, share):
    """One line of current: where it lies at every column, level but for a slow rise and fall."""
    turn = 2 * np.pi * np.arange(WIDTH) / WIDTH
    deep = 2.5 + share**1.2 * (rows - 6)
    swing = 0.8 + deep * 0.07
    path = sum(swing / waves * np.sin(waves * turn + rng.uniform(0, 6.3)) for waves in rng.choice([1, 2, 3, 5], 2, False))

    return np.clip(np.round(deep + path), 2, rows - 3).astype(int)


def lit_runs(seed, frame, frames, gap, shortest):
    """Where along it a thread shows: long runs that let out and draw in over the loop."""
    when = 2 * np.pi * frame / frames
    lie = wavy((1, WIDTH), 44, 1, seed)[0] + 0.32 * np.sin(when + 5 * wavy((1, WIDTH), 90, 1, seed + 1)[0])

    return long_runs((lie > gap)[None], shortest)[0], long_runs((lie > gap + 0.42)[None], 3)[0]


def silk(look, frame, frames=6, rows=80):
    out = clear(rows)
    ramp, light = (np.array(look[name], float) for name in ('ramp', 'light'))
    rng = np.random.default_rng(331)
    for i in range(look['threads']):
        path = thread(rng, rows, i / look['threads'])
        seen, bright = lit_runs(340 + i * 2, frame, frames, 0.3, 6)
        depth = tone_at(look, path)
        for x in np.flatnonzero(seen):
            y = path[x]
            out[y + 1, x] = (*ramp[max(depth[x] - 1, 0)], 255)
            out[y, x] = (*line_tone(ramp, light, depth[x], bright[x]), 255)

    if look['lace']:
        lay_lace(out, look, 2 * np.pi * frame / frames)

    return out


def lay_lace(out, look, when):
    """Foam in nets: the outlines of flat cells in a few long rafts, white only at a raft's heart."""
    shape = out.shape[:2]
    down = np.arange(shape[0])[:, None]
    cells = wavy(shape, 15, 3.2, 391) + 0.1 * np.sin(when + 4 * wavy(shape, 60, 8, 392))
    raft = wavy(shape, 80, 7, 393) - np.interp(down, [0, 2, 14, 34, 60], [2, 0.1, 0, 0.45, 2])
    for wide, bar, tone in ((0.2, 0.55, look['ramp'][5]), (0.15, 0.8, look['light'][0]), (0.12, 1.15, look['light'][2])):
        out[(np.abs(cells) < wide) & (raft > bar - look['lace'])] = (*tone, 255)


def line_tone(ramp, light, depth, bright):
    if depth >= 4:
        return light[depth - 4 + (1 if bright else 0)]

    return ramp[min(depth + (2 if bright else 1), 6)]


def glints(look, frame, frames=4, rows=44):
    """Each spark opens, holds and shuts in its own time; they lie in patches with calm between."""
    out = clear(rows)
    rng = np.random.default_rng(371)
    patch = wavy((1, WIDTH), 60, 1, 372)[0]
    colours = [colour for colour, often in look['glint'] for _ in range(often)]
    for _ in range(400):
        x, share = int(rng.integers(WIDTH)), rng.random() ** 1.6
        wait, long, pick = rng.random(), int(rng.integers(2, 6)), int(rng.integers(len(colours)))
        if patch[x] < 0.35 or rng.random() > 0.42:
            continue

        open_ = max(0, np.sin(2 * np.pi * (frame / frames + wait)))
        half = round(long * open_ / 2)
        if half:
            row = out[3 + int(share * (rows - 4))]
            row[np.arange(x - half - 1, x + half + 1) % WIDTH] = (*look['light'][2 if share < 0.3 else 0], 255)
            row[np.arange(x - half, x + half) % WIDTH] = (*colours[pick], 255)

    return out
