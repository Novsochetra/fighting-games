"""Sambor Prei Kuk's small animals, cut from the paintings: `dress/<name>-<frame>.png`.

    dig-moth-0..2       at rest on a cover, her wings drawn in, thrown up as she flies: what sits in the Dig and leaves
                        before a raider does, where the daylight zones have a dove
    dig-bat-0..2        a fruit bat asleep under a ledge, in his wings; he shifts, and an ear turns
    dig-rat             running, on the landing heap
    fx/far-bat-0..2     flying in the Dig
    gecko-0..2          on the walls, head up: at rest, its head turned, its tail's tip over
    fo-monitor-0..2     on its stone in the creek: at rest, its head up, its neck out
    ra-monitor-0..3     on the Ravine's step: it looks out, looks up, lies low, looks up from there
    ra-den-monitor-0..2 half out of its den, its head on the straw, up, and turned
    ra-snake-0..1, fi-dragonfly-0..1, mo-hare-0..1, and fo-bees-0..7 round the wild comb
    ants-0..3 and ra-ants-0..3   on their road along a root (`sp_ant_roads.py`)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_painted_small.py
"""
import math

import numpy as np
from PIL import Image

from sp_layers_west_kit import strip
from sp_painted import FLIP, animal, frames, nudged, packed, written
from sp_zone_ravine_den import LAST, TALL, WIDE, in_shade

# the Dig's own dark
DIM = dict(sat=0.6, light=0.82, air=(60, 64, 70), share=0.2)
RAVINE = dict(sat=0.9, light=1.05)


def moth():
    rests, drawn_in, raised = (animal('bk-life-small', number, sat=0.6, light=0.95) for number in (6, 7, 8))

    return [packed((26, 20), (way, 0, 19)) for way in (rests, drawn_in, raised)]


def bat():
    hangs = animal('pb-life-bats', 6, box=(7, 8, 19, 28), **DIM)
    ways = [hangs, nudged(hangs, (0, 5, 5, 12), right=-1), nudged(hangs, (6, 15, hangs.width, 20), right=1)]

    return [packed((14, 20), (way, 1, 19)) for way in ways]


def far_bats():
    """Across the day from the holes: wings up, half way, down."""
    boxes = (8, 11, 23, 21), (17, 22, 31, 32), (0, 0, 14, 10)
    beats = [animal('bk-life-bats', 4, box=box, sat=0.5, light=0.6) for box in boxes]

    return [packed((15, 11), (beat, 0, foot)) for beat, foot in zip(beats, (10, 9, 9))]


def gecko():
    clings = animal('bs-life-birds', 13, by=2, sat=0.7, light=0.9)
    ways = [clings, nudged(clings, (0, 0, clings.width, 5), right=-1), nudged(clings, (0, 18, clings.width, 23), right=1)]

    return [packed((16, 24), (way, 1, 23)) for way in ways]


def on_laterite(picture):
    values = np.asarray(picture).copy()
    mossy = (values[..., 3] > 0) & (values[..., 1] > values[..., 0].astype(int) + 8)
    # its eye's green stays
    mossy[:13, 31:] = False
    light = values[mossy][:, :3] @ np.array([0.3, 0.59, 0.11]) / 255
    values[mossy, :3] = np.clip(light[:, None] * np.array([330, 226, 178]), 0, 255).astype(np.uint8)

    return Image.fromarray(values, 'RGBA')


def forest_monitor():
    """The stone it lies on is its own painting's, its green matched to the forest's laterite."""
    lies = on_laterite(animal('bm-life-small', 5, box=(0, 0, 47, 31)))
    head = (32, 0, 47, 11)
    ways = [lies, nudged(lies, head, down=-1), nudged(lies, head, right=1)]

    return [packed((51, 30), (way, 2, 29)) for way in ways]


def ravine_monitor():
    walks = animal('sp-life-small', 0, box=(0, 0, 44, 18), **RAVINE)
    low = animal('sp-life-small', 0, box=(45, 0, 87, 18), **RAVINE)
    ways = [walks, nudged(walks, (28, 0, 43, 13), down=-1), low, nudged(low, (28, 0, 42, 13), down=-1)]

    return [packed((44, 19), (way, 0, 18)) for way in ways]


# the row of the straw he lies on, and how far his picture hangs over the den's own (`ra-den`)
STRAW, HIGHER = 15, 19


def den_monitor():
    out_of_it = animal('sp-life-small', 0, box=(0, 0, 44, 18), flip=True, sat=0.7, light=0.8, air=(48, 66, 74), share=0.2)
    head = (0, 0, 14, 9)
    ways = [out_of_it, nudged(out_of_it, head, down=-1), nudged(out_of_it, head, right=1)]

    # the den's last stone hides his hind legs
    before_him = strip(WIDE, [in_shade(*LAST)], height=TALL).crop((0, HIGHER, WIDE, TALL + HIGHER))
    shown = [packed((WIDE, TALL), (way, 5, STRAW)) for way in ways]
    for picture in shown:
        picture.paste((0, 0, 0, 0), (0, 0), before_him)

    return shown


def ravine_snake():
    rears = animal('np-life-small', 8, by=2, **RAVINE)

    return [packed((22, 15), (way, 0, 14)) for way in (rears, nudged(rears, (10, 0, rears.width, 5), right=1))]


def seep_dragonfly():
    """A size down from `dragonfly` and duller, so that it does not outshine the seep."""
    return [packed((16, 10), (animal('np-life-insects', number, by=2, sat=0.5, light=0.85), 0, 9)) for number in (5, 6)]


def court_hare():
    sits = animal('sp-life-small', 13, by=1.75)

    return [packed((15, 17), (way, 0, 16)) for way in (sits, nudged(sits, (0, 0, sits.width, 5), right=-1))]


# each bee's ring: (how wide, how tall, where on it at first, rounds in the eight frames)
RINGS = [(11, 7, 0.4, 1), (7, 8, 2.3, -1), (4, 5, 4.1, 1), (10, 4, 5.2, -1), (6, 9, 1.2, 1), (12, 9, 3.4, 1)]


def bees(frame, size=(30, 26)):
    placed = []
    for i, (wide, tall, start, rounds) in enumerate(RINGS):
        turn = start + rounds * frame * math.pi / 4
        x, y = round(size[0] / 2 + math.cos(turn) * wide), round(size[1] / 2 + math.sin(turn) * tall)
        flies = animal('pv-life-insects', 12 + (frame + i) % 2, air=(206, 186, 140), share=0.25)
        placed.append((flies.transpose(FLIP) if math.sin(turn) * rounds < 0 else flies, x - 2, y + 2))

    return packed(size, *placed)


DRESS = {
    'dig-moth': moth, 'dig-bat': bat, 'gecko': gecko, 'fo-monitor': forest_monitor, 'ra-monitor': ravine_monitor,
    'ra-den-monitor': den_monitor, 'ra-snake': ravine_snake, 'fi-dragonfly': seep_dragonfly, 'mo-hare': court_hare,
    'fo-bees': lambda: map(bees, range(8)),
}


def build():
    rat = {'dress/dig-rat': animal('bk-life-small', 11, by=2, **DIM)}

    dress = {name: picture for small, cut in DRESS.items() for name, picture in frames(f'dress/{small}', cut()).items()}

    return {**rat, **frames('fx/far-bat', far_bats()), **dress}


if __name__ == '__main__':
    written(build())
