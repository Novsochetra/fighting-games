"""How a painted stone wall of the rides ends in the open: along its own dark joints, never on a ruler's
line, with one unbroken dark line round it; and how its cold corner is brought to the warmth of the rest."""
import numpy as np

from np_rides_paint import GREY, cheapest_way

# as dark as a painted outline is, and how dark a wall's last pixel is against the stone it ends
INK, RIM = 34, 0.42
# how much of its colour and of its light the old stone keeps
AGED = (0.74, 0.94)


def in_steps(stretches, length):
    return np.repeat(np.array(stretches), -(-length // len(stretches)))[:length]


def in_waves(stretches, length):
    return np.interp(np.arange(length), np.linspace(0, length - 1, len(stretches)), stretches)


def ends_under(stone, stretches, pull=0.6, joints=0.35, course=in_steps):
    """What of `stone` (rgb) lies over a way through it from side to side: along dark joints, near the row
    each of the `stretches` of its columns asks for."""
    rows = np.arange(len(stone))[:, None]
    light = np.clip(stone @ GREY - 20, 0, 90)
    away = np.abs(rows - course(stretches, stone.shape[1])[None])

    return cheapest_way(1 + light * joints + away * pull)


def ends_beside(stone, stretches, pull=0.6, joints=0.35):
    """The same for its side: what lies left of a way through it from top to foot."""
    return ends_under(stone.transpose(1, 0, 2), stretches, pull, joints).T


def beside_clear(solid):
    clear = ~np.pad(solid, 1, mode='edge')

    return solid & (clear[:-2, 1:-1] | clear[2:, 1:-1] | clear[1:-1, :-2] | clear[1:-1, 2:])


def outlined(piece):
    """`piece` (rgba) without loose ink at its edge, then its last pixels all round a dark of their own
    colour, so that no line of it is broken into dashes."""
    out = piece.astype(float)
    for _ in range(2):
        edge = beside_clear(out[..., 3] > 0) & (out[..., :3] @ GREY < INK)
        out[edge] = 0

    edge = beside_clear(out[..., 3] > 0)
    out[edge, :3] = out[edge, :3] * RIM

    return out


def blurred(values, reach):
    """A mean over a square of `reach` each way, the picture going on beyond its edges."""
    for axis in (0, 1):
        ends = [(0, 0)] * values.ndim
        ends[axis] = (reach + 1, reach)
        total = np.cumsum(np.pad(values, ends, mode='edge'), axis)
        size = values.shape[axis]
        first, last = np.arange(size), np.arange(size) + reach * 2 + 1
        values = (np.take(total, last, axis) - np.take(total, first, axis)) / (reach * 2 + 1)

    return values


def aged(sheet):
    """The old well's stone a thousand years on: a quarter of its colour gone, and a little of its light."""
    out = sheet.astype(float)
    grey = (out[..., :3] @ GREY)[..., None]
    out[..., :3] = (grey + (out[..., :3] - grey) * AGED[0]) * AGED[1]

    return out


def warmed(sheet, share=0.7, reach=18):
    """Where the painter let a wall go blue-grey, it goes a good part of the way back to the colour of the
    rest of its rows: one soft multiply, its light and its stones as painted."""
    values = sheet.astype(float)
    solid = np.ones(sheet.shape[:2]) if sheet.shape[2] == 3 else (sheet[..., 3] > 0) * 1.0
    mean = blurred(values[..., :3] * solid[..., None], reach) + 1e-3
    hue = mean / (mean @ GREY)[..., None]
    warm = np.where(solid > 0, hue[..., 0] / hue[..., 2], np.nan)
    out = values.copy()
    for row in np.flatnonzero(solid.any(1)):
        wanted = hue[row][warm[row] >= np.nanquantile(warm[row], 0.6)].mean(0)
        out[row, :, :3] = values[row, :, :3] * (1 + (wanted / hue[row] - 1) * share)

    out[..., :3] = np.clip(out[..., :3], 0, 255)

    return out
