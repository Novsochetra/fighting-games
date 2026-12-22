"""Water on the Brick Terraces' own stone: the rain that comes down the stairs, tread to tread, in the cream
of the drains' falls, and the flood's light sliding over the inside of the vaults. All of it in whole pixels."""
import numpy as np
from PIL import Image

from pd_zone_terraces_blind import SHAFT
from pd_zone_terraces_falls import WATER

FRAMES = 4
LIGHT = np.array((92, 84, 58), float)

# each flight of a stair: its treads [nose, where its stone is whole from, right, row], each falling to the next on
# its left, in the picture's own pixels; the picture's left edge and top row in the zone
FLIGHTS = {
    # the last of it falls beside the post of the hoist's head frame, and wets the paving nowhere else
    'lower': dict(left=158, top=132, size=(40, 24), treads=((26, 26, 36, 4), (10, 10, 26, 12), (9, 9, 10, 20))),
    # the court's: four treads, the third of them longer than the rest, to a wet place on the paving
    'court': dict(left=718, top=100, size=(84, 40),
                  treads=((74, 74, 80, 4), (58, 62, 74, 12), (38, 38, 58, 20), (26, 28, 38, 28), (17, 17, 26, 36))),
}
TREAD_FALL = 8


def put(pixels, row, x, tone):
    if 0 <= row < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[row, x] = (*WATER[tone].astype(int), 255)


def film(pixels, left, right, row, frame):
    """The water on a tread, one row of it: lengths of light that slide to the nose, the stone's own edge between them."""
    for x in range(left, right):
        place = (x + frame * 3 + row * 5) % 12
        if place < 8:
            put(pixels, row, x, 4 if place < 3 else 3 if place < 5 else 2)


def thread(pixels, x, row, long, frame):
    """What finds a way over the tread's own face: one pixel wide, torn as it runs, thinner with every row."""
    for down in range(long):
        step = (down - frame * 2 + x) % 8
        if step < 6 - down // 3:
            put(pixels, row + 1 + down, x, 3 if step < 2 else 2)


def spill(pixels, nose, left, row, frame, floor):
    """Off the nose to the next tread: a strand one pixel past the stone and a torn one on its edge, and where they land
    three or four pixels of foam. `floor` is the next tread's left end."""
    for down in range(TREAD_FALL):
        step = (down - frame * 2) % 8
        x = max(left - 1 - down, nose - 1)
        if step < 6:
            put(pixels, row + down, x, 4 if step < 2 else 3 if step < 4 else 2)
        if down and step in (4, 5, 6):
            put(pixels, row + down, x + 1, 3 if step == 4 else 2)
    for aside in range(-3, 2):
        if (aside + frame) % 4 and nose + aside >= floor:
            put(pixels, row + TREAD_FALL, nose + aside, 4 if (aside + frame) % 2 else 3)
    if nose - 2 - frame % 2 >= floor:
        put(pixels, row + TREAD_FALL - 1 - frame % 2, nose - 2 - frame % 2, 3)


def trickle(flight, frame):
    width, height = flight['size']
    pixels = np.zeros((height, width, 4), np.uint8)
    treads = flight['treads']
    for nose, left, right, row in treads:
        film(pixels, left, right, row, frame)
    for (nose, left, right, row), lower in zip(treads, treads[1:]):
        if right - nose > 9:
            thread(pixels, nose + 3, row, 5, frame)
        if right - nose > 12:
            thread(pixels, nose + (right - nose) * 2 // 3, row, 8, frame + 2)
        spill(pixels, nose, left, row, frame, lower[0])

    return Image.fromarray(pixels)


# each vault the flood lies under: how wide, the rise its arch springs at, its crown, how deep the order
# set back in it shows
VAULTS = {'high': (60, 12, 41, 5), 'low': (58, -6, 22, 5), 'culvert': (34, 0, 20, 4), 'hoist': (48, -14, 12, 5), 'upper': (50, 12, 40, 5)}


def soffit(vault, frame):
    """The flood's light on the inside of a vault: three thin bands lying along its curve, each sliding on
    round it as the water moves, whole at the crown and gone down the sides. Light on black, to be added."""
    wide, spring, crown, order = VAULTS[vault]
    half, tall = wide / 2, crown - max(spring, 0)
    height = int(tall) + 1
    rows, columns = np.mgrid[0:height, 0:wide].astype(float)
    across, up = columns + 0.5 - half, height - rows - 1.5
    outer = (across / half) ** 2 + (up / tall) ** 2 < 1
    inner = (across / (half - order)) ** 2 + (up / (tall - order)) ** 2 < 1
    turn = np.arctan2(up / tall, across / half)
    depth = np.clip((1 - np.hypot(across / half, up / tall)) * half, 0, order)
    glow = np.zeros(rows.shape)
    for band, (speed, waves) in enumerate(((1, 7), (-1, 5), (1, 9))):
        row = 0.8 + band * order / 3 + 0.5 * np.sin(turn * waves + frame * speed * np.pi / 2)
        along = np.sin(turn * (waves + 4) + speed * frame * np.pi / 2 + band * 2)
        glow = np.where((np.abs(depth - row) < 0.55) & (along > -0.15), np.maximum(glow, 0.55 + 0.45 * (along > 0.55)), glow)
    glow = glow * outer * ~inner * np.clip((np.sin(turn) - 0.3) * 2.2, 0, 1)
    steps = np.floor(glow * 4 + 0.35) / 4

    out = np.zeros((height, wide, 4), np.uint8)
    out[..., :3] = (steps[..., None] * LIGHT).round()
    out[steps > 0, 3] = 255

    return Image.fromarray(out)


# the shaft's picture over the door: the door's own first column and row in it
DOOR_IN = dict(left=71, top=40)
MOTE_FRAMES = 12
MOTE = np.array((255, 236, 176), float)


def motes(frame, size=(152, 137), count=13):
    """Dust and the last drops that drift down inside the shaft of light, each brightest halfway on its own
    way and gone at both ends of it. Light on black, to be added."""
    wide, tall = size
    random = np.random.default_rng(12)
    out = np.zeros((tall, wide, 4), np.uint8)
    for _ in range(count):
        start, aside = random.uniform(0.22, 0.84), random.uniform(0.12, 0.88)
        part = (frame / MOTE_FRAMES + random.uniform(0, 1)) % 1
        down = (start + part * 0.12) * tall
        x = DOOR_IN['left'] + SHAFT['at'] + (down - DOOR_IN['top']) * SHAFT['lean'] + aside * (SHAFT['wide'] + (down - DOOR_IN['top']) * SHAFT['spread']) + 1.5 * np.sin(part * 7 + aside * 5)
        glow = round(np.sin(np.pi * part) * 3) / 3 * (0.6 + 0.4 * random.random())
        row, column = int(round(down)), int(round(x))
        if glow > 0 and 0 <= column < wide - 1:
            out[row, column] = (*(MOTE * glow).round().astype(int), 255)
            if random.random() < 0.3:
                out[row, column + 1] = (*(MOTE * glow * 0.6).round().astype(int), 255)

    return Image.fromarray(out)


def waters():
    out = {f'motes-{frame}': motes(frame) for frame in range(MOTE_FRAMES)}
    for frame in range(FRAMES):
        for name, flight in FLIGHTS.items():
            out[f'trickle-{name}-{frame}'] = trickle(flight, frame)
        for name in VAULTS:
            out[f'soffit-{name}-{frame}'] = soffit(name, frame)

    return out
