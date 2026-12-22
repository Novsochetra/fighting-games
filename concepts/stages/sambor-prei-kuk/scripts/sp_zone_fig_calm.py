"""Three things the Fig Ruin borrows, brought into its light: no near-black in their lines and no lone white grain.

    fi-pediment      `cv-pediment-half` a step quieter, as it lies behind a fight
    fi-gourds        `di-gourds`, its broken black outline the zone's dark blue-brown
    fi-tower-stump   `tower-stump`, a shade darker and less red, so the sledge of brick before it stands clear

    python3 sp_zone_fig_calm.py [--look]      (again after sp_dress.py)
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_zone_fig_draw import looked, only_looking
from sp_dress_kit import save

LUMA = (0.3, 0.59, 0.11)
# the zone's dark, warm on the lit side of a thing and cool on its far one
DARK, COOL = np.array((62, 52, 48), float), np.array((50, 58, 64), float)


def borrowed(name):
    return np.asarray(Image.open(art.GAME / f'backdrops/sambor-prei-kuk/dress/{name}.png').convert('RGBA')).astype(float)


def image_of(values):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def solid_of(values):
    return values[..., 3] == 255


def quieter(name, share, toward):
    """every tone drawn a share of the way to one of the zone's own, so its lines keep their order"""
    values = borrowed(name)
    solid = solid_of(values)
    values[solid, :3] = values[solid, :3] * (1 - share) + np.array(toward) * share

    return values


def softened(values, floor=66, ceiling=176):
    """its darkest tones on the zone's dark, and a grain far paler than all it touches on their middle"""
    solid = solid_of(values)
    light = values[..., :3] @ LUMA
    deep = solid & (light < floor)
    share = (light / floor * 0.45)[deep][:, None]

    across = np.mgrid[0:values.shape[0], 0:values.shape[1]][1] / values.shape[1]
    ground = np.where((across > 0.55)[..., None], COOL, DARK)[deep]
    values[deep, :3] = ground * (1 - share) + values[deep, :3] * share + 6 * share
    for y, x in zip(*np.nonzero(solid & (light > ceiling))):
        near = values[max(0, y - 1):y + 2, max(0, x - 1):x + 2].reshape(-1, 4)
        near = near[(near[:, 3] == 255) & (near[:, :3] @ LUMA < ceiling)]
        if len(near):
            values[y, x, :3] = near[:, :3].max(axis=0) * 0.6 + values[y, x, :3] * 0.4

    return values


def build():
    # its lines are cream on navy: brought to stone in half shade, then its deepest cuts to blue-teal
    pediment = quieter('cv-pediment-half', 0.36, (112, 112, 92))
    stump = quieter('tower-stump', 0.24, (86, 84, 80))
    stump[..., :3] *= np.where(solid_of(stump), 0.84, 1)[..., None]

    return {'fi-tower-stump': image_of(stump), 'fi-pediment': image_of(pediment), 'fi-gourds': image_of(softened(borrowed('di-gourds')))}


def main():
    made = build()
    looked(made, 10)
    if not only_looking():
        for name, image in made.items():
            save(image, name)

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
