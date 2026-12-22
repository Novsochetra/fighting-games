"""The edge round what the player strikes, in the zones' own light: warm brown where the sun is on it, deep teal on
the side away from it, so it stands apart from the wall without being ruled round in black."""
import numpy as np

LIT, SHADE = (84, 62, 50), (34, 54, 62)


def eased(values, ink):
    """`values` with every pixel of `ink` that lies against the air turned to one or the other"""
    solid = np.pad(values[..., 3] > 200, 1)
    air = {'above': ~solid[:-2, 1:-1], 'below': ~solid[2:, 1:-1], 'left': ~solid[1:-1, :-2], 'right': ~solid[1:-1, 2:]}
    dark = np.all(np.abs(values[..., :3] - np.array(ink[:3])) < 3, axis=2) & (values[..., 3] > 200)
    away = air['right'] | air['below']
    out = values.copy()
    out[dark & (air['above'] | air['left']) & ~air['below'], :3] = LIT
    out[dark & away & ~(air['above'] & ~air['right']), :3] = SHADE

    return out
