"""Round 3's soft effects for Bokor, drawn as covers in a few steps and written to art/r3/:

- tide-wisp-0..3: the fog tide parting round a raider, wisps curling away on either side and open
  in the middle, each swinging out then lifting (or hugging the ground) and tearing toward its tip,
- steam-wisp-0..3: a thin thread of steam swinging in an S up to 6 px out and back, coming apart
  from half way up, with two loose puffs drifting off the top,
- halo-amber: a lamp's round halo with a smooth fading rim and no dither,
- ride-wisp-a, ride-wisp-b: soft wisps for the cliff on the cable ride in place of the dithered
  strips, both ends fading to nothing.

It also writes v-r3-fx.png, every frame at 4x, to the folder it is run from.
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parents[1] / 'art/r3'


def stamp(cover, cx, cy, radius, value):
    height, width = cover.shape
    y0, y1 = max(0, int(cy - radius - 1)), min(height, int(cy + radius + 2))
    x0, x1 = max(0, int(cx - radius - 1)), min(width, int(cx + radius + 2))
    if y0 >= y1 or x0 >= x1:
        return

    rows, columns = np.mgrid[y0:y1, x0:x1]
    distance = np.hypot(columns - cx, rows - cy) / max(radius, 0.6)
    cover[y0:y1, x0:x1] = np.maximum(cover[y0:y1, x0:x1], np.clip(1 - distance, 0, 1) ** 0.8 * value)


def save(cover, name, top_colour=(236, 242, 241), bottom_colour=(205, 218, 220), levels=10):
    height, width = cover.shape
    cover = np.round(np.clip(cover, 0, 1) * levels) / levels
    down = np.arange(height)[:, None] / max(1, height - 1)
    rgb = (np.array(top_colour)[None, None, :] * (1 - down[..., None] * 0.5)
           + np.array(bottom_colour)[None, None, :] * (down[..., None] * 0.5))
    out = np.dstack([np.broadcast_to(rgb, (height, width, 3)).astype('uint8'), (cover * 255).astype('uint8')])
    image = Image.fromarray(out, 'RGBA')
    image.save(OUT / name)

    return image


WIDTH, HEIGHT = 80, 48
# each wisp: side, start height, how far it turns (up is positive) over its length, length, thickness
WISPS = [
    (-1, 30, 0.9, 30, 3.6), (-1, 18, 0.35, 22, 2.6), (-1, 40, -0.25, 26, 3.0),
    (1, 24, 0.6, 26, 3.2), (1, 37, -0.15, 32, 3.4), (1, 13, 1.1, 16, 2.2),
]


def tide(frame):
    rng = random.Random(7)
    cover = np.zeros((HEIGHT, WIDTH))
    progress = frame / 3
    peak = 0.5 * (1 - 0.6 * progress)
    for index, (side, y0, turn, length, thickness) in enumerate(WISPS):
        # the thin ones are gone first
        if frame == 3 and index in (1, 5):
            continue

        x = WIDTH / 2 + side * (7 + 9 * progress + index % 2 * 2)
        y = y0 - (turn > 0) * 3 * progress
        angle = 0.0
        steps = int(length * 1.1)
        for i in range(steps):
            along = i / (steps - 1)
            angle += turn / steps * (0.4 + 1.6 * along)
            x += side * math.cos(angle) * 1.0
            y -= math.sin(angle) * 1.0
            radius = thickness * math.sin(math.pi * min(1, along * 1.15 + 0.12)) ** 0.8 * (1 - 0.3 * progress) + 0.4
            if along > 0.7 and rng.random() < 0.25 + 0.45 * progress:
                continue

            stamp(cover, x + rng.uniform(-0.5, 0.5), y + rng.uniform(-0.7, 0.7), radius, peak * (1 - along * 0.45))

    return save(cover, f'tide-wisp-{frame}.png')


tide_frames = [tide(i) for i in range(4)]


def steam(frame):
    width, height = 18, 44
    rng = random.Random(11 + frame)
    cover = np.zeros((height, width))
    phase = frame * math.pi / 2
    steps = 70
    for i in range(steps):
        along = i / (steps - 1)
        y = height - 2 - along * (height - 5)
        x = 8.5 + 6.0 * math.sin(along * 5.4 + phase) * along ** 0.8 * (1 - 0.25 * along)
        radius = 1.7 * (1 - along) ** 0.8 + 0.45
        if along > 0.45 and ((i + frame * 4) % 7) < 3:
            continue

        stamp(cover, x, y, radius, 0.55 * (1 - along) ** 1.5 + 0.03)

    # two loose puffs drifting off the top
    for k in range(2):
        drift_x = min(15, max(2, 8.5 + 6 * math.sin(5.4 + phase) + rng.uniform(-3, 3)))
        stamp(cover, drift_x, 4 + k * 4 + frame % 2, 1.2, 0.12)

    return save(cover, f'steam-wisp-{frame}.png', levels=8)


steam_frames = [steam(i) for i in range(4)]

size = 48
rows, columns = np.mgrid[0:size, 0:size]
distance = np.hypot(columns - 23.5, rows - 23.5) / 24
alpha = np.clip(1 - distance, 0, 1) ** 2.1 * 0.95
halo = np.zeros((size, size, 4), 'uint8')
halo[..., :3] = (255, 186, 104)
halo[..., 3] = (alpha * 255).astype('uint8')
core = np.clip(1 - distance / 0.35, 0, 1)[..., None]
halo[..., :3] = (np.array([255, 186, 104]) * (1 - core) + np.array([255, 226, 160]) * core).astype('uint8')
Image.fromarray(halo, 'RGBA').save(OUT / 'halo-amber.png')


def ride_wisp(seed, name, width=256, height=22):
    rng = random.Random(seed)
    cover = np.zeros((height, width))
    columns = np.arange(width)[None, :]
    rows = np.arange(height)[:, None]
    for i in range(5):
        cx = rng.uniform(40, width - 40)
        cy = rng.uniform(7, height - 7)
        reach_x = rng.uniform(50, 110)
        reach_y = rng.uniform(3, 6)
        distance = ((columns - cx) / reach_x) ** 2 + ((rows - cy) / reach_y) ** 2
        cover = np.maximum(cover, np.clip(1 - distance, 0, 1) ** 0.8 * rng.uniform(0.3, 0.5))

    cover *= np.clip(np.minimum(columns, width - 1 - columns) / 40, 0, 1)

    return save(cover, name, levels=16)


ride_wisp_a = ride_wisp(1, 'ride-wisp-a.png')
ride_wisp_b = ride_wisp(2, 'ride-wisp-b.png')

sheet = Image.new('RGBA', (4 * 84 * 4, (56 + 48 + 26) * 4 + 40), (96, 116, 126, 255))
for i, image in enumerate(tide_frames):
    sheet.alpha_composite(image.resize((image.width * 4, image.height * 4), Image.NEAREST), (i * 84 * 4, 0))

for i, image in enumerate(steam_frames):
    sheet.alpha_composite(image.resize((image.width * 4, image.height * 4), Image.NEAREST), (i * 80, 56 * 4 + 10))

halo_image = Image.open(OUT / 'halo-amber.png')
sheet.alpha_composite(halo_image.resize((192, 192), Image.NEAREST), (360, 56 * 4 + 10))
sheet.alpha_composite(ride_wisp_a.resize((512, 44), Image.NEAREST), (600, 56 * 4 + 10))
sheet.alpha_composite(ride_wisp_b.resize((512, 44), Image.NEAREST), (600, 56 * 4 + 70))
sheet.convert('RGB').save('v-r3-fx.png')
