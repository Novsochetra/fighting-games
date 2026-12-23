"""What hangs from under the raiders' timber and the old spans in the Rubble Field, each of its own length: rope
ends and creepers."""
import numpy as np

from bm_props_bits import cord
from bm_props_matter import put
from bm_scene_field_ferns import creeper


def vine(out, x, top, long, seed, tone=0.74):
    """A creeper that has come down between the boards, pale enough to show in their shade."""
    light = np.full((out.height, out.width), np.nan)
    creeper(light, x, top, min(long, out.height - top), seed, tone)

    return put(out, light, 'leaf')


def rope_end(out, x, top, long, frayed=True):
    """A rope left hanging: it bends where it was coiled, and its end has come undone."""
    bend = top + long * 2 // 3
    cord(out, (x, top), (x - 1, bend))
    cord(out, (x - 1, bend), (x + 1, top + long), light=0.62)
    if frayed and top + long + 1 < out.height:
        for side in (0, 2):
            out.light[top + long + 1, x + side], out.ink[top + long + 1, x + side] = 0.9, 'rope'

    return out


def loop(out, x, top, wide, deep):
    """A rope slung between two nails under the boards."""
    steps = np.linspace(0, np.pi, wide * 2)
    for i, turn in enumerate(steps):
        column, row = round(x + wide * i / len(steps)), round(top + np.sin(turn) * deep)
        if 0 <= row < out.height and 0 <= column < out.width:
            out.light[row, column], out.ink[row, column] = 0.78 - 0.28 * (i % 3 == 2), 'rope'

    return out
