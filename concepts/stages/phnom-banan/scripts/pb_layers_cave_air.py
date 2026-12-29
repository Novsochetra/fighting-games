"""The clean-ups after a drawn cut: the air it took along goes again, and so do loose crumbs."""
import numpy as np
from PIL import Image


def grown_by_one(mask):
    wide = np.pad(mask, 1, constant_values=False)
    lines = wide[:-2] | wide[1:-1] | wide[2:]

    return lines[:, :-2] | lines[:, 1:-1] | lines[:, 2:]


def swept(picture, reach=12):
    """Crumbs a cut left in the air go: only what hangs together with a body of three by three stays."""
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    kept = ~grown_by_one(~solid)
    for _ in range(reach):
        kept = grown_by_one(kept) & solid

    values[~kept] = 0

    return Image.fromarray(values, 'RGBA')


def freed(picture, is_air, reach=9):
    """The air a drawn corner took along is eaten from the outline inward, never deeper than `reach`,
    so a hollow within the stone keeps its shade."""
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    airy = solid & is_air(*(values[..., i].astype(int) for i in range(3)))
    open_air = ~solid
    for _ in range(reach):
        wide = np.pad(open_air, 1, constant_values=False)
        beside = wide[:-2, 1:-1] | wide[2:, 1:-1] | wide[1:-1, :-2] | wide[1:-1, 2:]
        open_air |= airy & beside

    values[open_air] = 0

    return swept(Image.fromarray(values, 'RGBA'))
