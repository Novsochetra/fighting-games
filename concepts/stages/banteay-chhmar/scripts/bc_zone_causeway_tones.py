"""The colours of the causeway's own pieces: a painting's stones, its leaves and its laterite each put
on the ramp the tile kit of the road is painted from, so an arcade joins the wall it stands in."""
import numpy as np
from PIL import Image

STONE = ('#1b3338', '#30474a', '#505f5a', '#727664', '#918f74', '#aba486', '#c2b998', '#ddd3b0')
HONEY = ('#1e3436', '#384844', '#5f624e', '#867d59', '#a59366', '#bda777', '#d1bc8a', '#e8d9ae')
# between the two, for a wall that may hold sixteen colours and no more
WALL = ('#1c3337', '#344849', '#5a6054', '#7f7c5f', '#9f956f', '#b8a981', '#cdbc92', '#e8dbb4')
MOSS = ('#2a4540', '#44623f', '#6a7e49', '#98a260')
LATERITE = ('#3d403c', '#5f5146', '#80654f', '#a3825f')
WOOD = ('#2a2e30', '#4b3f38', '#6e5442', '#93704f', '#b99466', '#d9bd8c')
CLOTH = ('#2c3a36', '#4a5442', '#6a7050', '#878b60', '#a8a878')


def colours(ramp):
    return np.array([[int(ink[i:i + 2], 16) for i in (1, 3, 5)] for ink in ramp], float)


def light_of(rgb):
    return rgb @ np.array([0.3, 0.59, 0.11])


def on_ramp(light, ramp, reach, lift=1):
    """The step of the ramp each light lies on, `reach` the lights its ends stand for; a `lift` under 1
    brings the middle tones up."""
    low, high = reach
    share = np.clip((light - low) / max(1, high - low), 0, 1) ** lift
    steps = np.clip(share * len(ramp), 0, len(ramp) - 1).astype(int)

    return colours(ramp)[steps]


def is_leaf(rgb):
    red, green, blue = (rgb[:, i] for i in range(3))

    return (green > red * 0.86) & (green > blue * 1.5)


def is_red(rgb):
    red, green, _ = (rgb[:, i] for i in range(3))

    return red > green * 1.45


def ramped(picture, ramps, tests, reaches=None, lift=1):
    """Every pixel on the ramp of the first test it passes; the last ramp takes the rest. A ramp's
    ends are the lights of 2 and 98 in a hundred of its own pixels, or those `reaches` gives."""
    values = np.asarray(picture.convert('RGBA')).copy()
    solid = values[..., 3] > 127
    rgb = values[solid][:, :3].astype(float)
    left, out = np.ones(len(rgb), bool), rgb.copy()
    for number, ramp in enumerate(ramps):
        mine = left & (tests[number](rgb) if number < len(tests) else True)
        left &= ~mine
        if mine.any():
            light = light_of(rgb[mine])
            reach = (reaches or {}).get(number, tuple(np.percentile(light, (2, 98))))
            out[mine] = on_ramp(light, ramp, reach, lift)

    values[~solid] = 0
    values[solid] = np.column_stack([out, np.full(len(out), 255)]).round()

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def masoned(picture):
    return ramped(picture, (MOSS, LATERITE, WALL), (is_leaf, is_red), lift=0.72)


def stepped(picture, ramps, by, where):
    """The pixels `where` picks so many steps down (or up) their own ramp, never off its end."""
    values = np.asarray(picture).copy()
    for ramp in ramps:
        inks = colours(ramp).astype(np.uint8)
        found = [(values[..., :3] == ink).all(-1) & where & (values[..., 3] > 0) for ink in inks]
        for step, here in enumerate(found):
            values[here, :3] = inks[min(len(inks) - 1, max(0, step + by))]

    return Image.fromarray(values, 'RGBA')
