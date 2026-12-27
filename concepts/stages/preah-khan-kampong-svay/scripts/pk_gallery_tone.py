"""The colour of the Fallen Galleries' stone. ChatGPT painted it warm brown, while the zone's set pieces are grey-buff
with teal-green shade: every tone moves most of the way to a buff as light as it was, the sun's hot edges least.
"""
import numpy as np

from pk_sheet import light, solid

# the set pieces' own stone, from its lines to its glints
BUFF = np.array([
    *[[16, 26, 34], [24, 40, 48], [44, 64, 68], [82, 90, 82], [124, 118, 92]],
    *[[162, 144, 106], [196, 170, 118], [230, 198, 138], [250, 226, 168]],
], float)
BUFF_LIGHT = BUFF @ [0.299, 0.587, 0.114]


def aged(values, share=0.62, hot_share=0.12):
    """A picture in the galleries' stone, each pixel as light as it was."""
    out = values.copy()
    paint = solid(out)
    own = out[paint, :3]
    tone = light(own)
    buff = np.stack([np.interp(tone, BUFF_LIGHT, BUFF[:, i]) for i in range(3)], axis=1)
    heat = np.clip((own[:, 0] - own[:, 2] - 95) / 45, 0, 1) * (tone > 105)
    moved = (share + (hot_share - share) * heat)[:, None]
    out[paint, :3] = own + (buff - own) * moved

    return out


def all_aged(part):
    """Every picture of a kit's parts, however they are nested."""
    if isinstance(part, dict):
        return {key: all_aged(value) for key, value in part.items()}

    return [all_aged(value) for value in part] if isinstance(part, list) else aged(part)
