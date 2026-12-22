"""What breaks the walk line of a top so it is never one ruled line: crumbs and small stones lying on it, dents
worn into its edge, and a few dry tufts. Drawn in the top's own tones, the run still going round.
"""
import numpy as np

from sp_kits_colour import light

LIP = 16


def tones_of(run):
    """The top's own darkest, body and lightest at its walk line, from the pixels that are there."""
    rows = run[LIP:LIP + 3].reshape(-1, 4)
    solid = rows[rows[:, 3] > 200, :3]
    order = np.argsort(light(solid))

    return [solid[order[int(len(order) * share)]] for share in (0.08, 0.5, 0.9)]


def lump(out, x, wide, tall, tones):
    """A crumb of earth or a small stone on the walk line: rounded, lit on top, its right side dark."""
    dark, body, pale = tones
    length = out.shape[1]
    for y in range(tall):
        inset = y * (wide // 3 + 1) // max(1, tall)
        for step in range(inset, wide - inset):
            tone = pale if y == tall - 1 or step == inset else dark if step == wide - inset - 1 else body
            out[LIP - 1 - y, (x + step) % length] = [*tone, 255]


def dent(out, x, wide, tones):
    # a place worn off the edge: its walk line in the dark, the row under it in the body
    length = out.shape[1]
    for step in range(wide):
        column = (x + step) % length
        if out[LIP, column, 3] > 200:
            out[LIP, column, :3] = tones[0]
            out[LIP + 1, column, :3] = tones[1]


def crumbed(run, spec, seed):
    """`spec`: crumbs and dents for every 100 px of top, how wide and tall a crumb may be."""
    random = np.random.default_rng(seed)
    out = run.copy()
    tones = tones_of(run)
    length = run.shape[1]
    for _ in range(int(spec.get('dents', 0) * length / 100)):
        dent(out, int(random.integers(length)), int(random.integers(2, 5)), tones)

    for _ in range(int(spec.get('crumbs', 0) * length / 100)):
        wide = int(random.integers(2, spec.get('wide', 6)))
        lump(out, int(random.integers(length)), wide, int(random.integers(1, spec.get('tall', 3) + 1)), tones)

    return out
