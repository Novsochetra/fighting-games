"""The Ash King's stand-in sheets (`khan-ash.png` and `packed/khan-ash.png`): Gravel Khan's frames
with their palette moved to the plan's king, the red sash and cloth burnt to charcoal with an ember
edge, the leather darkened toward soot-bronze. Only the palettes change, so the packed sheet's
frames stay where the atlas finds them.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bs_boss.py
"""
import colorsys

from PIL import Image

from bs_cut import GAME

ENEMIES = GAME / 'assets/sprites/enemies'


def ashen(red, green, blue):
    hue, light, sat = colorsys.rgb_to_hls(red / 255, green / 255, blue / 255)
    reddish = (hue < 0.035 or hue > 0.95) and sat > 0.35 and light > 0.12
    leather = 0.035 <= hue < 0.11 and light < 0.42 and sat > 0.2
    if reddish:
        # charcoal cloth, its brightest folds the embers' orange
        return (210, 104, 46) if light > 0.5 else (round(46 + light * 60), round(40 + light * 40), round(42 + light * 40))

    if leather:
        return tuple(round(channel * 255) for channel in colorsys.hls_to_rgb(0.09, light * 0.85, sat * 0.55))

    return red, green, blue


def recoloured(path):
    image = Image.open(path)
    palette = image.getpalette()
    out = []
    for i in range(0, len(palette), 3):
        out.extend(ashen(*palette[i:i + 3]))

    image.putpalette(out)

    return image


if __name__ == '__main__':
    for name in ('khan.png', 'packed/khan.png'):
        source = ENEMIES / name
        target = source.with_name('khan-ash.png')
        recoloured(source).save(target, optimize=True)
        print(target.relative_to(GAME))
