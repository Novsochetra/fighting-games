"""The citadel's four raiders, until their own frames are drawn: the old raiders' sheets with their
palettes moved so each reads as its own kind (only the palette changes, so the packed sheets' frames
stay where the atlas finds them):

    lurker   (assassin)  robes a deep teal-black like the citadel's shade, a red-check krama
    firepot  (bomber)    shirt sooted charcoal, trousers dark olive, the turban a krama red
    mantlet  (bulwark)   steel armour and plank shield turned bronze and timber
    breaker  (ox)        dusty grey-rose hide, as if caked in the stone he prises loose

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bs_raiders.py
"""
import colorsys

from PIL import Image

from bs_cut import GAME

ENEMIES = GAME / 'assets/sprites/enemies'


def hls(colour):
    return colorsys.rgb_to_hls(*(channel / 255 for channel in colour))


def rgb(hue, light, sat):
    return tuple(round(channel * 255) for channel in colorsys.hls_to_rgb(hue % 1, min(1, light), min(1, sat)))


def lurker(colour):
    hue, light, sat = hls(colour)
    if light < 0.3 and 0.0 <= hue < 0.17:
        return rgb(0.52, light * 1.05, max(sat, 0.25) * 0.9)

    return colour


def firepot(colour):
    # the flame on his pot (very bright or very saturated) and his skin stay as they are
    hue, light, sat = hls(colour)
    if 0.035 < hue < 0.078 and sat > 0.6 and 0.36 < light < 0.5:
        return rgb(0.02, light * 0.6, 0.15)

    if 0.1 < hue < 0.125 and 0.55 < sat < 0.8 and 0.6 < light < 0.72:
        return rgb(0.99, light * 0.62, 0.55)

    if 0.08 < hue < 0.11 and 0.3 < sat < 0.5 and 0.5 < light < 0.66:
        return rgb(0.14, light * 0.55, 0.25)

    return colour


def mantlet(colour):
    hue, light, sat = hls(colour)
    if 0.45 < hue < 0.72 and sat < 0.6:
        return rgb(0.085, light * 0.92, 0.35 + sat * 0.4)

    return colour


def breaker(colour):
    hue, light, sat = hls(colour)
    if 0.02 < hue < 0.12 and sat > 0.2 and light < 0.6:
        return rgb(0.02, light * 1.05, sat * 0.35)

    return colour


RAIDERS = {'assassin': ('lurker', lurker), 'bomber': ('firepot', firepot), 'bulwark': ('mantlet', mantlet),
           'ox': ('breaker', breaker)}


def recoloured(path, change):
    image = Image.open(path)
    palette = image.getpalette()
    out = []
    for i in range(0, len(palette), 3):
        out.extend(change(tuple(palette[i:i + 3])))

    image.putpalette(out)

    return image


if __name__ == '__main__':
    for source, (name, change) in RAIDERS.items():
        for folder in (ENEMIES, ENEMIES / 'packed'):
            path = folder / f'{source}.png'
            if path.exists():
                recoloured(path, change).save(folder / f'{name}.png', optimize=True)
                print((folder / f'{name}.png').relative_to(GAME))
