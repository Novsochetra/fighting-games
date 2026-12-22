"""The light that moves on the Old Moat's scenery, painted into the layers it lies on so whatever stands nearer
passes in front of it: the candle breathing in the far round tower's doorway (`flow` of raft-mid) and the sun
caught on the open water (`flow` of raft-water). Each is a sheet of frames side by side.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_light.py; after raft-mid
"""
import numpy as np
from PIL import Image

from sp_art import GAME, save
from sp_layers_west_kit import FOLDER, folded, image, rgba

# the doorway in raft-mid.png: its first column and row, its size, and the flame's foot
DOOR = (545, 114, 21, 22)
FLAME = (555, 128)
# between its posts, down to the bushes that stand before it
PASSAGE = (551, 559, 121, 134)
WARM = [(42, 37, 42), (74, 52, 50), (116, 68, 52), (164, 100, 58), (210, 146, 78), (242, 198, 120)]
FIRE = [(255, 248, 214), (255, 210, 112), (236, 142, 58)]
# (how strongly it burns, how many rows tall, how far its tip leans) frame by frame
BREATHS = [(0.78, 3, 0), (0.66, 2, 0), (0.74, 3, 1), (0.62, 2, 0), (0.84, 4, 0), (0.7, 2, 0)]


def doorway(values, strength, tall, lean):
    left, top, wide, high = DOOR
    out = values[top:top + high, left:left + wide].copy()
    ys, xs = np.mgrid[top:top + high, left:left + wide].astype(float)
    far = np.hypot(xs - FLAME[0], (ys - FLAME[1] + 1) * 0.85) / strength
    red, green, blue = (out[..., i] for i in range(3))
    first, last, head, floor = PASSAGE
    inside = (xs >= first) & (xs <= last) & (ys >= head) & (ys <= floor) & (green < 78 + (red > green + 24) * 40) & (red + 12 > green)
    glow = np.clip(5 - far / 2.3, 0, 5)
    # stepped, its edges a little broken, never a smooth fall
    step = np.floor(glow + ((xs * 7 + ys * 13) % 5) * 0.07).clip(0, 5).astype(int)
    out[inside, :3] = np.array(WARM, float)[step][inside]
    # the jambs and the lintel's underside take a little of it
    beside = ~inside & (out[..., 3] > 0) & (far < 11)
    share = (0.42 * (1 - far / 11) * strength)[..., None]
    out[beside, :3] = (out[..., :3] * (1 - share) + np.array((246.0, 170.0, 88.0)) * share)[beside]
    column, foot = FLAME[0] - left, FLAME[1] - top
    for up in range(tall):
        tone = FIRE[2 if up == tall - 1 else 0 if up in (1, 2) else 1]
        out[foot - up, column + (lean if up > 1 else 0), :3] = tone

    out[foot + 1, column - 1:column + 2, :3] = (244, 232, 200)
    seen = np.zeros(out.shape[:2], bool)
    seen[inside | beside] = True
    out[~seen & (far > 11)] = 0

    return out


def door():
    values = rgba(Image.open(GAME / FOLDER / 'raft-mid.png'))
    frames = [doorway(values, *breath) for breath in BREATHS]

    return image(np.concatenate(frames, axis=1))


# the sun's own spots on the water: (x along the sheet, row, kind), thickest toward the far bank
SUNNY = 1000, 26, 4
GLINT, PALE = (252, 252, 232), (214, 236, 214)
STAR = {0: [(0, 0)], 1: [(-1, 0), (1, 0), (0, -1), (0, 1)], 2: [(-2, 0), (2, 0), (0, -2), (0, 2), (-3, 0), (3, 0)]}


def glint(out, x, y, size, long):
    # a dash on the crest of a ripple, a star of it when the sun is full in it
    for dx in range(-long // 2, long - long // 2):
        out[y, (x + dx) % out.shape[1]] = (*PALE, 255)

    for ring in range(size):
        for dx, dy in STAR[ring]:
            if 0 <= y + dy < out.shape[0]:
                out[y + dy, (x + dx) % out.shape[1]] = (*(GLINT if ring < 2 else PALE), 255)


def sun():
    wide, high, count = SUNNY
    rng = np.random.default_rng(12)
    spots = [(int(x + rng.integers(0, 24)), int(3 + rng.random() ** 1.6 * 19), int(rng.integers(0, count)), rng.random()) for x in range(6, wide - 30, 27)]
    frames = []
    for frame in range(count):
        out = np.zeros((high, wide, 4))
        for x, y, late, strong in spots:
            beat = (frame + late) % count
            if beat == 3:
                continue

            glint(out, x, y, (1, 3, 1)[beat] if strong > 0.72 else (0, 1, 0)[beat], (3, 5, 4)[beat] + round(strong * 3))

        frames.append(out)

    return image(np.concatenate(frames, axis=1))


# the landing torch's light on the wall behind it, to be added: far redder than a flame, as it lies on teal stone, which
# turns an amber light grey. It gives out in steps with a wandering edge, no ring of it whole
EMBER = np.array((1.0, 0.33, 0.0))


def torch_glow(wide, tall, bright, steps=9):
    rows, columns = np.indices((tall, wide)).astype(float)
    across, down = (columns - (wide - 1) / 2) / (wide / 2), (rows - (tall - 1) / 2) / (tall / 2)
    turn = np.arctan2(down, across)
    away = np.hypot(across, down) * (1.08 + 0.07 * np.sin(turn * 5 + 1) + 0.05 * np.sin(turn * 11 + 2))
    light = np.floor(np.clip(1 - away, 0, 1) ** 1.6 * steps + 0.35) / steps
    out = np.zeros((tall, wide, 4))
    out[..., :3] = light[..., None] * EMBER * bright
    out[..., 3] = np.where(light > 0, 255, 0)

    return image(out)


if __name__ == '__main__':
    for name, made in (('raft-door', door()), ('raft-glints', sun())):
        save(folded(made), f'{FOLDER}/{name}.png')
        print(name, made.size)
    for name, made in (('raft-torch', torch_glow(80, 60, 230)), ('raft-torch-small', torch_glow(38, 32, 255))):
        save(folded(made), f'{FOLDER}/fx/{name}.png')
