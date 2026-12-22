"""What time and the Yeak did to the two pedestals: the twin's face worn blank, and the broken cap of
the one he stepped down from."""
import numpy as np
from PIL import Image

from pd_zone_court_ink import dot, hexed

# the stone's face, in the twin's own picture: worn to the shape of the head alone
FACE = (17, 12, 31, 27)
FRESH = hexed('#8c8a74', '#b8b294', '#dcd2ac')
CRACK = (52, 60, 58)


def worn_blank(statue, box=FACE, rounds=3):
    """Carving in `box` smoothed away: each pixel the mean of its stone neighbours, put back on the
    statue's own colours, the low sun's rim left as it is."""
    pixels = np.asarray(statue).astype(float).copy()
    left, top, right, foot = box
    patch = pixels[top:foot, left:right]
    solid = patch[..., 3] > 0
    rim = (patch[..., 0] > 200) & (patch[..., 2] < 150)
    stone = solid & ~rim
    light = patch[..., :3] @ np.array([0.3, 0.59, 0.11])
    for _ in range(rounds):
        padded = np.pad(np.where(stone, light, np.nan), 1, mode='edge')
        near = np.stack([padded[1 + dy:1 + dy + light.shape[0], 1 + dx:1 + dx + light.shape[1]]
                         for dy in (-1, 0, 1) for dx in (-1, 0, 1)])
        count = np.maximum(1, (~np.isnan(near)).sum(axis=0))
        light = np.where(stone, np.nansum(near, axis=0) / count, light)
    colours = sorted({tuple(colour) for colour in patch[stone][:, :3].astype(int)}, key=sum)
    ramp = np.array(colours[len(colours) // 5:], float)
    ramp_light = ramp @ np.array([0.3, 0.59, 0.11])
    for y, x in zip(*np.nonzero(stone)):
        patch[y, x, :3] = ramp[np.argmin(np.abs(ramp_light - light[y, x]))]

    return Image.fromarray(pixels.astype(np.uint8))


def forsaken(stone):
    """The pedestal he stepped down from: the stumps of his ankles broken off rough on its cap, pale
    fresh chips round them, a crack from there down through the cap, and none of the moss."""
    room = 5
    pixels = np.zeros((stone.height + room, stone.width, 4), np.uint8)
    pixels[room:] = np.asarray(stone)
    middle = stone.width // 2
    for left, tops in ((middle - 11, (2, 4, 4, 3, 5, 5, 3, 2)), (middle + 6, (3, 4, 5, 4, 4, 2, 1))):
        for i, tall in enumerate(tops):
            for up in range(tall):
                tone = FRESH[2 if up == tall - 1 else 1 if i < 4 else 0]
                dot(pixels, left + i, room - up, tone)
    for x, y, tone in ((4, 1, 2), (5, 1, 1), (9, 2, 2), (14, 1, 1), (22, 1, 2), (23, 2, 1), (31, 1, 1), (36, 2, 2)):
        dot(pixels, x, room + y, FRESH[tone])
    x = middle + 5
    for y, step in enumerate((0, 0, 1, 0, 1, 1, 0, -1, 0, 1)):
        x += step
        dot(pixels, x, room + 1 + y, CRACK)
        dot(pixels, x + 1, room + 1 + y, FRESH[1 if y < 5 else 0])

    return Image.fromarray(pixels)
