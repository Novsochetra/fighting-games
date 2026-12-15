"""Colour moves on a whole kit. The upper tiers' sandstone: the lower tiers' own kit, weathered darker under the storm. Every
piece keeps its stone and outline; its colours go a step darker and greyer toward lichen, and the
grass of its lips and tops toward the dry olive of a windswept terrace. A kit brighter or redder
than its zone's painted backdrop is `toned` down a step so it sits in the zone's light.
"""
import numpy as np

LICHEN = np.array([78, 94, 92], dtype=np.float64)
OLIVE = np.array([132, 140, 70], dtype=np.float64)


def greenish(rgb):
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    return (green > red * 1.05) & (green > blue * 1.1)


def weathered(cell, darken=0.8, lichen=0.3, olive=0.35):
    out = cell.astype(np.float64)
    rgb = out[..., :3]
    grass = greenish(rgb)
    stone = ~grass
    rgb[stone] = (rgb[stone] * darken) * (1 - lichen) + LICHEN * lichen
    rgb[grass] = rgb[grass] * 0.85 * (1 - olive) + OLIVE * olive
    out[..., :3] = rgb

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def each(parts, change):
    return {
        name: [change(cell) for cell in found] if isinstance(found, list) else change(found)
        for name, found in parts.items()
    }


def lichened(parts, stone=True):
    if stone:
        return each(parts, weathered)

    return each(parts, lambda cell: weathered(cell, darken=1.0, lichen=0.0))


def toned(parts, value, saturation):
    def change(cell):
        out = cell.astype(np.float64)
        grey = out[..., :3].mean(axis=2, keepdims=True)
        out[..., :3] = (grey + (out[..., :3] - grey) * saturation) * value

        return np.clip(np.rint(out), 0, 255).astype(np.uint8)

    return each(parts, change)
