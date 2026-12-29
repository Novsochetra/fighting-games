"""The boats that lie at the Sangker bridge, from the ordered sheet: the mat-roofed boat, the rice barge
under its thatch, the dugout, the cargo boat with a krama over its bamboo; each with a wet dark line at
its foot. And what flies from the bridge's poles, a krama in the wind, six pictures of it."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_dress_day_tools import mirrored, trim
from pb_fit import folded, shrunk
from pb_zone_bridge_poles import keep
from pb_zone_bridge_house import unblackened
from pb_zone_bridge_things import boat, seasoned

# a krama's weave: undyed, where a red thread crosses an undyed one, and red; turned from the light and lit
CLOTH = (((206, 184, 150), (174, 96, 72), (142, 40, 36)), ((250, 236, 206), (214, 112, 76), (184, 50, 40)))
FRAMES = 6


def afloat(picture, wet=4):
    """Its last rows wet: darker, and leaning to the river's own teal."""
    values = np.asarray(picture.convert('RGBA')).astype(float).copy()
    height = values.shape[0]
    for row in range(height - wet, height):
        share = 0.3 + 0.12 * (row - height + wet)
        values[row, :, :3] = values[row, :, :3] * (1 - share) + np.array((38, 74, 70)) * share
    values[values[..., 3] == 0] = 0

    return folded(Image.fromarray(values.round().astype(np.uint8)), 16)


def worn(picture):
    """The new blue of the boat's paint gone to the river's own grey teal."""
    values = np.asarray(picture).copy()
    blue = (values[..., 3] > 0) & (values[..., 2].astype(int) > values[..., 0].astype(int) + 24)
    light = values[blue][:, :3] @ (0.3, 0.59, 0.11)
    values[blue, :3] = np.clip(np.outer(light / 86, (62, 122, 128)), 0, 255).astype(np.uint8)

    return Image.fromarray(values)


def smaller(picture, width):
    return shrunk(folded(picture, 18), width=width)


def krama(frame, long=24, wide=7):
    """A checked cloth knotted at its top: each row a little later in the same wave than the one over it."""
    out = np.zeros((long + 3, wide + 14, 4), np.uint8)
    turn = frame / FRAMES * 2 * np.pi
    for row in range(long):
        swing = np.sin(row * 0.34 - turn) * row * 0.17 + row * 0.26
        slope = np.cos(row * 0.34 - turn)
        left = 1 + round(swing)
        for column in range(wide - (row < 3) * 2):
            lit = slope > -0.25
            dyed = (column // 2) % 2 + (row // 2) % 2
            colour = CLOTH[int(lit)][dyed]
            if row >= long - 2 and (column + row) % 2:
                continue
            out[row + 1 + (column > 3 and row > 6), min(out.shape[1] - 1, max(0, left + column))] = (*colour, 255)

    return Image.fromarray(out)


LAMP = ((52, 36, 28), (92, 62, 40), (140, 98, 58), (188, 142, 84), (226, 186, 120))


def lantern(frame):
    """The road's oil lantern in old brass: its ink and its cold blue tin turn brown, its flame stays."""
    values = np.asarray(Image.open(BACKDROPS / f'dress/lantern-hung-{frame}.png').convert('RGBA')).copy()
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    metal = (values[..., 3] > 0) & ((red < blue + 24) | (red < 70))
    light = values[metal][:, :3] @ (0.3, 0.59, 0.11)
    values[metal, :3] = np.array(LAMP)[np.clip(light / 26, 0, 4).astype(int)].astype(np.uint8)

    return Image.fromarray(values)


def drifting():
    """A sampan that has slipped its rope, seen past the posts: the ordered one, worn as the house is."""
    return folded(seasoned(unblackened(Image.open(BACKDROPS / 'dress/sampan.png').convert('RGBA')), turn=2, fade=0.8), 14)


def build():
    for frame in range(4):
        keep(f'br-lantern-{frame}', lantern(frame))
    keep('br-sampan', drifting())
    keep('br-matboat', afloat(smaller(worn(boat(0)), 118)))
    keep('br-dugout', folded(boat(1), 16))
    keep('br-barge', afloat(smaller(boat(2), 128)))
    keep('br-cargo', afloat(mirrored(smaller(boat(3), 116))))
    for frame in range(FRAMES):
        keep(f'br-krama-{frame}', krama(frame))


if __name__ == '__main__':
    build()
    for name in ('br-matboat', 'br-dugout', 'br-barge', 'br-cargo', 'br-krama-0'):
        print(name, trim(Image.open(BACKDROPS / f'dress/{name}.png')).size)
