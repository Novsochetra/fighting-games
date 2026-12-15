"""The citadel's light, drawn additive (`fx/<name>.png`, src/render/scene/ambient/fx-sprite.js): no
glow is baked into a plate or a sprite. Halos and pools are one colour whose cover steps down to
nothing over a few dithered levels, so no hard rim or smooth blur shows; flames, embers, the fire
wall, light shafts and the sunrise rays are the painted sheets on black, kept as painted.

    halo-fire, halo-torch, halo-lamp    round glows of a fire basket, a torch and an oil lamp
    pool-fire, pool-torch               the light a fire lays on the paving
    halo-sun                            the sun's own glow behind the towers
    shaft-dawn-96, shaft-dawn-140       a low shaft of dawn through a doorway, leaning left
    window-fire                         fire behind a stone window's balusters
    flame-small-0..3, flame-big-0..3    flames in four frames
    firewall                            a run of flame along a roof or the oil
    embers-<i>                          sparks, a spray, a shower and falling embers
    rays-<i>, sun-flare                 the sunrise between the towers when the king falls
"""
import numpy as np

from bs_art import BAYER, black_fx, contact, picture, pieces, resized, save, trimmed

LEVELS = 6
FIRE = (255, 150, 60)
TORCH = (255, 176, 84)
LAMP = (255, 206, 120)
DAWN = (255, 196, 130)
SUN = (255, 236, 180)


def dithered(cover):
    height, width = cover.shape
    threshold = BAYER[np.arange(height)[:, None] % 4, np.arange(width)[None, :] % 4]
    level = np.floor(cover * LEVELS)

    return ((level + (threshold < cover * LEVELS - level)) / LEVELS).clip(0, 1)


def light(cover, colour, peak):
    # additive: the colour itself scaled by the cover, on full alpha where it adds anything
    cover = dithered(cover) * peak
    values = np.dstack([np.array(colour)[None, None, :] * cover[..., None], np.where(cover > 0, 255, 0)])

    return picture(values)


def halo(size, colour, peak=0.85, power=1.6):
    ys, xs = np.mgrid[0:size, 0:size]
    distance = np.hypot(xs - (size - 1) / 2, ys - (size - 1) / 2) / (size / 2)

    return light(np.clip(1 - distance, 0, 1) ** power, colour, peak)


def pool(width, height, colour, peak=0.7):
    ys, xs = np.mgrid[0:height, 0:width]
    distance = np.hypot((xs - (width - 1) / 2) / (width / 2), (ys - (height - 1) / 2) / (height / 2))

    return light(np.clip(1 - distance, 0, 1) ** 1.3, colour, peak)


def shaft(width, height, lean=0.35, colour=DAWN, peak=0.55):
    # wider at its foot, brightest on the floor, its sides ragged by the dither, leaning left
    ys, xs = np.mgrid[0:height, 0:width]
    down = ys / (height - 1)
    middle = width * 0.75 - lean * ys
    half = 4 + down * width * 0.32
    across = np.clip(1 - np.abs(xs - middle) / half, 0, 1)

    return light(across ** 0.9 * (0.25 + 0.75 * down), colour, peak)


def painted(name, index, height, join=6):
    found = pieces(black_fx(name).convert('RGBA'), join=join)

    return trimmed(resized(found[index][1], height / found[index][1].height))


def frames(name, height, count=4):
    found = pieces(black_fx(name).convert('RGBA'), join=6)

    return [trimmed(resized(image, height / image.height)) for _, image in found[:count]]


def kept(prefix, name, scale, smallest=60):
    # the sheet's pieces big enough to be a picture of their own (single sparks are the game's)
    found = [trimmed(resized(image, scale)) for _, image in pieces(black_fx(name).convert('RGBA'), join=10)]
    found = [image for image in found if image.width * image.height >= smallest]

    return {f'{prefix}-{i}': image for i, image in enumerate(found)}


def build():
    out = {
        'halo-fire': halo(64, FIRE, 0.95, 1.3),
        'halo-torch': halo(48, TORCH, 0.95, 1.3),
        'wash-torch': pool(44, 64, TORCH, 0.4),
        'halo-lamp': halo(22, LAMP, 0.75),
        'pool-fire': pool(88, 14, FIRE, 0.85),
        'pool-torch': pool(72, 12, TORCH, 0.8),
        'halo-sun': halo(120, SUN, 0.6, 2.2),
        'shaft-dawn-96': shaft(56, 96),
        'shaft-dawn-140': shaft(80, 140),
        'window-fire': painted('bs-fx-glow', 4, 16),
        'firewall': trimmed(resized(black_fx('bs-fx-firewall'), 0.09)),
    }
    out.update({f'flame-small-{i}': image for i, image in enumerate(frames('bs-fx-flame-small', 12))})
    out.update({f'flame-big-{i}': image for i, image in enumerate(frames('bs-fx-flame-big', 30))})
    out.update(kept('embers', 'bs-fx-embers', 0.1))
    out.update(kept('rays', 'bs-fx-sunrise', 0.16))

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'fx/{name}.png')
        print(name, image.size)

    # the halo the game breathes on every lit flame of the dressing (tile-dress.js dressLights)
    save(halo(48, TORCH, 0.7), 'glow-halo.png')
    contact(list(made.items()), 'fx.png', 3, colour=(0, 0, 0), columns=8)
